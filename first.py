# Flask is the main class that represents your web application
# Imports the Flask class from the flask module
from flask import Flask

# Creates an instance of the Flask class
# __name__ is a special Python variable that represents the name of the current module
# This helps Flask determine the root path for templates and static files
app = Flask(__name__)

# @app.route() is a decorator that tells Flask what URL should trigger our function
@app.route("/")

# method call, this will be executed with root url
def home():
    return "Hello, Flask Workshop!"

# ensures this code only runs when the script is executed directly (not when imported)
if __name__ == "__main__":
    app.run(debug=True)

# Automatic reloading when code changes
# Detailed error messages in the browser
# Debug mode (only use in development!)