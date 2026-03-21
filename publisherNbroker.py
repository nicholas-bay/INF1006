import paho.mqtt.client as mqtt
from gpiozero import DistanceSensor
import RPi.GPIO as GPIO
import time
import cv2

ULTRASONIC_TRIGGER_PIN = 27
ULTRASONIC_ECHO_PIN = 17
PIR_PIN = 22

ULTRASONIC_DISTANCE = 0.3

PUBLISH_WINDOW_TIME_SEC = 30

broker = "192.168.1.2" # subscriber IP
port = 1883
topic = "sensor/DR1"
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(broker, port, 60)

ultrasonic = DistanceSensor(echo=ULTRASONIC_ECHO_PIN, trigger=ULTRASONIC_TRIGGER_PIN)
GPIO.setmode(GPIO.BCM)
GPIO.setup(PIR_PIN, GPIO.IN)
cap = cv2.VideoCapture(0)
fgbg = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=50)

window_start = time.time()
person_detected_count = 0
try:
    while True:
        pir_detected = GPIO.input(PIR_PIN) == 1
        try:
            distance = ultrasonic.distance
        except Exception:
            distance = None
        ultrasonic_detected = False
        if distance is not None and distance < ULTRASONIC_DISTANCE:
            ultrasonic_detected = True
        ret, frame = cap.read()
        camera_detected = False
        if ret:
            frame = cv2.resize(frame, (640, 480))
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            mask = fgbg.apply(gray)
            _, mask = cv2.threshold(mask, 250, 255, cv2.THRESH_BINARY)
            mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, None, iterations=2)
            contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            for c in contours:
                if cv2.contourArea(c) > 4000:
                    camera_detected = True
                    break
        
        person_detected = pir_detected or ultrasonic_detected or camera_detected
        if person_detected:
            person_detected_count += 1

        current_time = time.time()
        print(
            f"PIR: {pir_detected} | "
            f"Camera: {camera_detected} | "
            f"Ultrasonic: {ultrasonic_detected} | "
            f"Count: {person_detected_count} ({int(current_time - window_start)}s)"
        )

        if current_time - window_start >= PUBLISH_WINDOW_TIME_SEC:
            payload = True if person_detected_count > 0 else False
            client.publish(topic, payload)
            print(f"\nPublished -> {payload} ")
            window_start = current_time
            person_detected_count = 0
        time.sleep(0.1)
except KeyboardInterrupt:
    print("\nStopping publisher...")
finally:
    cap.release()
    cv2.destroyAllWindows()
    GPIO.cleanup()
    client.disconnect()
    print("Cleanup complete.")