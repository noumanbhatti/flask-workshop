from flask import Flask, render_template, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def homepage():
    # Get current server time
    server_time = datetime.now()
    # Pass it to the template
    return render_template("clock.html", server_time=server_time)

@app.route("/get_time")
def get_time():
    # API endpoint to get current server time
    return jsonify({"time": datetime.now().strftime('%Y-%m-%d %H:%M:%S')})

if __name__ == "__main__":
    app.run(debug=True)