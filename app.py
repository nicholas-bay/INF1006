from flask import Flask, render_template, jsonify

# Initialize the Flask application
app = Flask(__name__)


# retrieve room vacancy status
def get_sensor_data():
    """
    This is where your ultrasonic sensor code goes. 
    You would read the distance. If distance < threshold (e.g., 100cm), 
    return "occupied", otherwise return "vacant".
    """
    # MOCK DATA: Replace this with your actual sensor readings!
    room1_status = "vacant" # E.g., if sensor_1_distance < 100
    room2_status = "occupied"   # E.g., if sensor_2_distance < 100
    
    # return json file so that data can be sent over via GET request
    return {
        "room1": room1_status,
        "room2": room2_status
    }


# Define the route for the default URL ('/')
@app.route('/')
def home():
    # Render the HTML file located in the templates folder
    return render_template('index.html')

# API endpoint to send sensor data to the HTML page
@app.route('/status')
def status():
    # Gets the string from your sensors and sends it as JSON
    current_status = get_sensor_data()
    return jsonify(current_status)


# Run the app if this file is executed directly
if __name__ == '__main__':
    # host='0.0.0.0' allows you to view the site from other devices on your Wi-Fi/same network
    # To do this:
    # 1. Use ipconfig in terminal to get your laptop's (which is acting as server) IP Address
    # 2. On a separate device, type in the IP Address followed by port number
    # e.g. 192.168.1.26:5000 (as defined below)
    app.run(debug=True, host='0.0.0.0', port=5000)