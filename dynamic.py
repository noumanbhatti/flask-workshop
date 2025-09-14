from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def homepage():
    # Get current server time
    server_time = datetime.now()
    # Pass it to the template
    return render_template("time.html", server_time=server_time)

if __name__ == "__main__":
    app.run(debug=True)