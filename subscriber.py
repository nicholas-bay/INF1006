import paho.mqtt.client as mqtt
from flask import Flask, render_template, jsonify
import threading
import json

# Flask web server setup
app = Flask(__name__)

# Global variable to store received messages
received_data = []

# Define MQTT callback when a message is received

latest_data = {
    "ultrasonic": False,
    "microphone": False,
    "person": False
}

def on_message(client, userdata, msg):
    global latest_data

    payload = json.loads(msg.payload.decode())
    latest_data = payload

    print("Received:", latest_data)

# Function to run the MQTT client loop
def run_mqtt():
    broker = "localhost"  # Broker running on the same machine as Flask web server
    client = mqtt.Client()
    client.connect(broker, 1883, 60)

    # List of topics to subscribe to
    topics = ["sensor/DR1", "sensor/DR2"]

    # Subscribe to each topic
    for topic in topics:
        client.subscribe(topic)
        print(f"Subscribed to {topic}")

    # Set the message callback
    client.on_message = on_message

    # Start the MQTT client loop to keep listening for messages
    client.loop_start()

# Flask route to display the main page
@app.route('/')
def index():
    return render_template('index.html', data=received_data)

# Flask route to serve received data as JSON
@app.route('/get_data')
def get_data():
    return jsonify(latest_data)

# Run the Flask server in a separate thread
def run_flask():
    app.run(host='0.0.0.0', port=5001)

# Start MQTT and Flask in parallel
if __name__ == "__main__":
    # Start MQTT client in a separate thread
    mqtt_thread = threading.Thread(target=run_mqtt)
    mqtt_thread.start()

    # Start Flask web server
    run_flask()