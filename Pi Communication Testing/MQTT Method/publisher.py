# import paho.mqtt.client as mqtt
# import time
# import random

# # Connect to the broker (now acting as subscriber as well)
# broker = "10.218.84.161"
# port = 1883
# topic = "sensor/DR2"

# client = mqtt.Client()
# client.connect(broker, port, 60)

# print("Publishing mock sensor data...")

# while True:
#     # Simulate a random sensor value between 0 and 100
#     sensor_value = random.randint(0, 100)

#     # Format the message with the sensor value
#     message = f"Temperature: {sensor_value}"
    
#     # Publish the message to the topic
#     client.publish(topic, message)
    
#     print("Sent:", message)

#     time.sleep(2)  # Send data every 2 seconds

import paho.mqtt.client as mqtt
import time
from gpiozero import DistanceSensor
import RPi.GPIO as GPIO

# Initialize the sensors
ultrasonic = DistanceSensor(echo=17, trigger=27)
SOUND_PIN = 22
GPIO.setmode(GPIO.BCM)
GPIO.setup(SOUND_PIN, GPIO.IN)

# MQTT setup
broker = "10.218.84.161"
port = 1883
topic = "sensor/data"

client = mqtt.Client()
client.connect(broker, port, 60)

print("Publishing real sensor data...")

try:
    while True:
        # Read data from the ultrasonic sensor
        ultrasonic_detected = ultrasonic.distance < 0.3

        # Read data from the microphone sensor (assuming it detects sound)
        microphone_detected = GPIO.input(SOUND_PIN) == 0  # Low when sound is detected (LM393 module)

        # Create the message
        # message = f"Ultrasonic Distance: {ultrasonic_distance} m, Detected: {'Yes' if ultrasonic_detected else 'No'}, Microphone Detected: {'Yes' if microphone_detected else 'No'}"
        message = f"Ultrasonic Sensor: {'Detected' if ultrasonic_detected else 'Not Detected'}\nMicrophone Sensor: {'Detected' if microphone_detected else 'Not Detected'}\n-----------------------------\n"
        #print(f"Microphone Sensor: {'Detected' if microphone_detected else 'Not Detected'}")
        # print("-----------------------------")
        # Publish to the MQTT topic
        client.publish(topic, message)
        
        print("Sent:", message)

        time.sleep(2)  # Send data every 2 seconds

except KeyboardInterrupt:
    GPIO.cleanup()  # Clean up GPIO settings if the program is interrupted