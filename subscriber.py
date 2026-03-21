import paho.mqtt.client as mqtt
from flask import Flask, render_template, jsonify
import threading

app = Flask(__name__)

room_status = {
    "room1": False,
    "room2": False
}

def on_message(client, userdata, msg):
    global room_status
    payload = msg.payload.decode().strip().lower()
    detected = payload == "true"
    if msg.topic == "sensor/DR1":
        room_status["room1"] = detected
    elif msg.topic == "sensor/DR2":
        room_status["room2"] = detected
    print(f"Received from {msg.topic}: {detected}")
    print("Room status:", room_status)

def run_mqtt():
    broker = "localhost"
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.connect(broker, 1883, 60)
    client.subscribe("sensor/DR1")
    client.subscribe("sensor/DR2")
    client.on_message = on_message
    client.loop_forever()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get_data")
def get_data():
    return jsonify(room_status)

def run_flask():
    app.run(host="0.0.0.0", port=5001)

if __name__ == "__main__":
    mqtt_thread = threading.Thread(target=run_mqtt, daemon=True)
    mqtt_thread.start()
    run_flask()