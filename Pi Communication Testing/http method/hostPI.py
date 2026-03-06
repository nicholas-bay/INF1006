from flask import Flask, request

# Initialize Flask app
app = Flask(__name__)

# Route to handle POST request
@app.route('/send-data', methods=['POST'])
def receive_data():
    # Get data from POST request
    data = request.form.get('data')
    if data:
        print(f"Received data: {data}")
        return "Data received successfully!", 200
    else:
        return "No data received", 400

# Run the server
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)  # Listen on all interfaces at port 5000