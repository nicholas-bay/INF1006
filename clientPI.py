import time
import requests

# Set Pi 2's IP address
host_ip = '192.168.1.4'  # Replace with Pi 2's IP address
url = f'http://{host_ip}:5000/send-data'

# Simulate continuous data readings
while True:
    # Simulate reading from an IoT device
    data = {'data': 'Sensor Reading: 23.4C'}  # Replace with actual sensor data
    
    # Send HTTP POST request with the data
    response = requests.post(url, data=data)
    print(f"Server response: {response.text}")

    # Wait for some time before sending the next data (e.g., every 2 seconds)
    time.sleep(2)