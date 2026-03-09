import paho.mqtt.client as mqtt

def on_message(client, userdata, msg):
    print("Received:", msg.payload.decode())

broker = "10.218.84.161"  # Pi IP address

client = mqtt.Client()
client.connect(broker, 1883, 60)

client.subscribe("sensor/data")
client.on_message = on_message

client.loop_forever()