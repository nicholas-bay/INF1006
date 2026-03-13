import paho.mqtt.client as mqtt
from flask import Flask, render_template, jsonify
import threading
import json

# Flask web server setup
app = Flask(__name__)

# Global variable to store received messages
received_data = []

def on_message(client, userdata, msg):

    try:
        payload = json.loads(msg.payload.decode())

        motion = payload.get("motion", False)
        ultrasonic = payload.get("ultrasonic", False)
        person = payload.get("person", False)

        if msg.topic == "sensor/DR1":
            room_status["room1"] = person

        elif msg.topic == "sensor/DR2":
            room_status["room2"] = person

        print("Received:", payload)
        print("Room status:", room_status)

    except Exception as e:
        print("Error decoding JSON:", e)


def run_mqtt():

    broker = "localhost"

    client = mqtt.Client()
    client.connect(broker, 1883, 60)

    client.subscribe("sensor/DR1")
    client.subscribe("sensor/DR2")

    client.on_message = on_message

    client.loop_start()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/get_data")
def get_data():
    return jsonify(room_status)


def run_flask():
    app.run(host="0.0.0.0", port=5001)


if __name__ == "__main__":

    mqtt_thread = threading.Thread(target=run_mqtt)
    mqtt_thread.start()

    run_flask()