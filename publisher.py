import paho.mqtt.client as mqtt
from gpiozero import DistanceSensor
import RPi.GPIO as GPIO
import time
import json
import cv2

# --- Initialize Camera ---
cap = cv2.VideoCapture(0)
fgbg = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=50)
time.sleep(2) # allow camera to stabilize

# --- Initialize Hardware Sensors ---
ultrasonic = DistanceSensor(echo=17, trigger=27)

PIR_PIN = 22
GPIO.setmode(GPIO.BCM)
GPIO.setup(PIR_PIN, GPIO.IN)

# --- Initialize MQTT ---
broker = "172.20.10.2"
port = 1883
topic = "sensor/DR1"

client = mqtt.Client()
client.connect(broker, port, 60)

print("System starting...")
print("Initializing PIR sensor (60 seconds)...")
time.sleep(60)

print("Sensors ready. Monitoring...")

# Use a timer to control MQTT publishing without freezing the camera
last_publish_time = time.time()

try:
    while True:
        # 1. PIR Motion Logic
        pir_detected = GPIO.input(PIR_PIN) == 1

        # 2. Ultrasonic Distance Logic
        try:
            distance = ultrasonic.distance
        except Exception:
            distance = None

        ultrasonic_detected = False
        if distance is not None and distance <= 1:
            ultrasonic_detected = distance < 0.3

        # 3. Camera Motion Logic
        ret, frame = cap.read()
        if not ret:
            continue

        # Resize and process frame
        frame = cv2.resize(frame, (640, 480))
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        mask = fgbg.apply(gray)
        _, mask = cv2.threshold(mask, 250, 255, cv2.THRESH_BINARY)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, None, iterations=2)
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        camera_detected = False
        for c in contours:
            if cv2.contourArea(c) > 4000:   # ignore small movement
                camera_detected = True
                break

        # 4. Overall Occupancy Logic
        # Now we check if ANY of the three sensors detected something
        person_detected = pir_detected or camera_detected or ultrasonic_detected

        # 5. MQTT Publishing (throttled to roughly every 2 seconds)
        current_time = time.time()
        if current_time - last_publish_time >= 2.0:
            message = json.dumps({
                "pir_motion": pir_detected,
                "camera_motion": camera_detected,
                "ultrasonic": ultrasonic_detected,
                "person": person_detected
            })

            client.publish(topic, message)
            last_publish_time = current_time

            # Local debug output
            print(f"PIR: {pir_detected} | Cam: {camera_detected} | Ultra: {ultrasonic_detected}")
            print(f"Person detected: {person_detected}")
            print(f"Sent MQTT: {message}")
            print("-" * 30)

        # A very tiny sleep just to prevent the CPU from maxing out at 100%
        time.sleep(0.05)

except KeyboardInterrupt:
    print("\nStopping program")

finally:
    # This block ensures everything shuts down safely even if the program crashes
    cap.release()
    cv2.destroyAllWindows()
    GPIO.cleanup()
    client.disconnect()
    print("Cleanup complete.")