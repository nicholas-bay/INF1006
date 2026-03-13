import paho.mqtt.client as mqtt
from flask import Flask, render_template, jsonify
import threading

# Flask web server setup
app = Flask(__name__)

# Global variable to store received messages
received_data = []

# Define MQTT callback when a message is received
def on_message(client, userdata, msg):
    print(f"Received from {msg.topic}: {msg.payload.decode()}")
    received_data.append(f"{msg.topic}: {msg.payload.decode()}")  # Add topic and message to the list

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
    return render_template('mqttTest.html', data=received_data)

# Flask route to serve received data as JSON
@app.route('/get_data')
def get_data():
    return jsonify(received_data)  # Return the list of received data as JSON

# Run the Flask server in a separate thread
def run_flask():
    app.run(host='0.0.0.0', port=5000)

# Start MQTT and Flask in parallel
if __name__ == "__main__":
    # Start MQTT client in a separate thread
    mqtt_thread = threading.Thread(target=run_mqtt)
    mqtt_thread.start()

    # Start Flask web server
    run_flask()