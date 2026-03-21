# MQTT Raspberry Pi Setup (Publisher + Subscriber)
This project sets up a 2-node MQTT system using Raspberry Pi:
* Publisher Pi → Sends data (sensors / dummy data)
* Subscriber Pi → Hosts MQTT broker + receives data + optional Flask UI

# Subscriber Pi Setup (Broker + UI)
## 1. Update System
```bash
sudo apt update
```
## 2. Install MQTT Broker
```bash
sudo apt install mosquitto mosquitto-clients -y
```
## 3. Enable & Start Broker
```bash
sudo systemctl enable mosquitto
sudo systemctl start mosquitto
```
## 4. Verify Broker Status
```bash
sudo systemctl status mosquitto
```
## 5. Install Python Dependencies
```bash
pip install paho-mqtt flask
```
## 6. Configure Broker (Allow External Connections)
Edit config:
```bash
sudo nano /etc/mosquitto/mosquitto.conf
```
Add:
```txt
listener 1883
allow_anonymous true
```
Restart broker:
```bash
sudo systemctl restart mosquitto
```
## 7. Get Subscriber Pi IP Address
```bash
hostname -I
```
Example:
`192.168.1.10`

Use this IP in your publisher code.
# Publisher Pi Setup (Sensor Node)
## 1. Update System
```bash
sudo apt update
```
## 2. (Optional) Install MQTT Clients for Testing
```bash
sudo apt install mosquitto-clients -y
```
## 3. Install Python Dependencies
```bash
pip install paho-mqtt
```
## 4. (Optional) Sensor / Camera Dependencies

OpenCV:
```bash
pip install opencv-python numpy
```
GPIO:
```bash
pip install RPi.GPIO
```
Alternative (system OpenCV):
```bash
sudo apt install python3-opencv
```
# Network Requirements
* Both Pis must be on the same WiFi network
* MQTT default port: 1883
* Ensure firewall does not block port 1883