from flask import Flask, render_template, jsonify, Response
from detect import generate_frames, get_detections

app = Flask(__name__)


def get_sensor_data():
    room1_status = "vacant"
    room2_status = "occupied"

    return {
        "room1": room1_status,
        "room2": room2_status
    }


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/status')
def status():
    current_status = get_sensor_data()
    return jsonify(current_status)

@app.route('/detections')
def detections():
    objs = get_detections()

    if not objs:
        return jsonify({"objects": []})

    return jsonify({"objects": objs})

@app.route('/video')
def video():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')
# retrieve room vacancy status
def get_sensor_data():

    detected_objects = get_detections()

    if len(detected_objects) > 0:
        room1_status = "occupied"
    else:
        room1_status = "vacant"

    # room2 still mock
    room2_status = "vacant"

    return {
        "room1": room1_status,
        "room2": room2_status
    }
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)