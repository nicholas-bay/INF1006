import paho.mqtt.client as mqtt
import time

PUBLISH_WINDOW_TIME_SEC = 2

broker = "192.168.1.2" # subscriber IP
port = 1883
topic = "sensor/DR2"
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(broker, port, 60)

state = False
try:
    while True:
        state = not state
        payload = True if state else False
        client.publish(topic, payload)
        print(f"Published -> {payload} ({int(state)})")
        time.sleep(PUBLISH_WINDOW_TIME_SEC)
except KeyboardInterrupt:
    print("\nStopping dummy publisher...")
finally:
    client.disconnect()
    print("Cleanup complete.")