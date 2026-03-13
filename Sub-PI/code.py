from gpiozero import DistanceSensor
import RPi.GPIO as GPIO
from time import sleep

# ultrasonic sensor
ultrasonic = DistanceSensor(echo=17, trigger=27)

# microphone sensor
SOUND_PIN = 22
GPIO.setmode(GPIO.BCM)
GPIO.setup(SOUND_PIN, GPIO.IN)

try:
    while True:

        ultrasonic_detected = ultrasonic.distance < 0.3

        # LM393 modules LOW when sound detected
        microphone_detected = GPIO.input(SOUND_PIN) == 0

        # person detection condition
        person_detected = ultrasonic_detected and microphone_detected

        # print
        print(f"Ultrasonic Sensor: {'Detected' if ultrasonic_detected else 'Not Detected'}")
        print(f"Microphone Sensor: {'Detected' if microphone_detected else 'Not Detected'}")
        print("-----------------------------")

        sleep(0.1)

except KeyboardInterrupt:
    GPIO.cleanup()