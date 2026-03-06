import paho.mqtt.client as mqtt
import time

# Initialize the MQTT client
client = mqtt.Client()

# Connect to the broker (e.g., Mosquitto on Pi 2)
client.connect("192.168.1.4", 1883, 60)  # Replace with Pi 2's IP address

# Publish continuous data
while True:
    data = "Sensor Reading: 23.4C"  # Replace with actual sensor data
    client.publish("sensor/data", data)  # Publish data to the topic
    print(f"Sent: {data}")
    
    # Wait for a few seconds before sending the next data
    time.sleep(2)