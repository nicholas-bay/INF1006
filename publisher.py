# sub PIs

import paho.mqtt.client as mqtt
from gpiozero import DistanceSensor
import RPi.GPIO as GPIO
import time
import json

# Ultrasonic sensor
ultrasonic = DistanceSensor(echo=17, trigger=27)

# PIR sensor
PIR_PIN = 22
GPIO.setmode(GPIO.BCM)
GPIO.setup(PIR_PIN, GPIO.IN)

# MQTT setup
broker = "172.20.10.2"
port = 1883
topic = "sensor/DR1"

client = mqtt.Client()
client.connect(broker, port, 60)

print("System starting...")
print("Initializing PIR sensor (60 seconds)...")
time.sleep(60)

print("Sensors ready. Monitoring...")

try:
    while True:

        # PIR motion
        motion_detected = GPIO.input(PIR_PIN) == 1

        # Ultrasonic distance
        try:
            distance = ultrasonic.distance
        except:
            distance = None

        # Filter ultrasonic readings
        if distance is not None and distance <= 1:
            ultrasonic_detected = distance < 0.3
        else:
            ultrasonic_detected = False

        # Occupancy logic
        person_detected = motion_detected or ultrasonic_detected

        # MQTT message
        message = json.dumps({
            "motion": motion_detected,
            "ultrasonic": ultrasonic_detected,
            "person": person_detected
        })

        client.publish(topic, message)

        # Local debug output
        print("Motion:", motion_detected)
        print("Ultrasonic:", ultrasonic_detected)
        print("Person detected:", person_detected)
        print("Sent MQTT:", message)
        print("--------------------------")

        time.sleep(2)

except KeyboardInterrupt:
    print("Stopping program")
    GPIO.cleanup()