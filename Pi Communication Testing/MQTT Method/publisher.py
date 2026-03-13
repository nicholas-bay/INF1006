import paho.mqtt.client as mqtt
import time
import random

# Connect to the broker (now acting as subscriber as well)
broker = "10.218.84.161"
port = 1883
topic = "sensor/DR2"

client = mqtt.Client()
client.connect(broker, port, 60)

print("Publishing mock sensor data...")

while True:
    # Simulate a random sensor value between 0 and 100
    sensor_value = random.randint(0, 100)

    # Format the message with the sensor value
    message = f"Temperature: {sensor_value}"
    
    # Publish the message to the topic
    client.publish(topic, message)
    
    print("Sent:", message)

    time.sleep(2)  # Send data every 2 seconds