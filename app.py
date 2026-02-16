from flask import Flask, render_template

# Initialize the Flask application
app = Flask(__name__)

# Define the route for the default URL ('/')
@app.route('/')
def home():
    # Render the HTML file located in the templates folder
    return render_template('index.html')

# Run the app if this file is executed directly
if __name__ == '__main__':
    app.run(debug=True)