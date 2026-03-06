import paho.mqtt.client as mqtt

# Callback function when message is received
def on_message(client, userdata, msg):
    print(f"Received message: {msg.payload.decode()}")

# Initialize the MQTT client
client = mqtt.Client()

# Set up the broker (e.g., Mosquitto running locally on Pi 2)
client.connect("localhost", 1883, 60)

# Subscribe to a topic
client.subscribe("sensor/data")

# Set up callback for when a message is received
client.on_message = on_message

# Start the MQTT loop to listen for messages
client.loop_start()

# Keep the program running
input("Press Enter to exit...")