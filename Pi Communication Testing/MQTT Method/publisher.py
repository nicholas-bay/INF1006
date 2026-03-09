import paho.mqtt.client as mqtt
import time
import random

# Connect to the broker running on the Pi
broker = "localhost"
port = 1883
topic = "sensor/data"

client = mqtt.Client()
client.connect(broker, port, 60)

print("Publishing sensor data...")

while True:
    
    # simulate sensor value
    sensor_value = random.randint(0, 100)

    message = f"Temperature: {sensor_value}"
    
    client.publish(topic, message)
    
    print("Sent:", message)

    time.sleep(2)