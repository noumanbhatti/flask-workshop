# Import the Flask class and render_template function from the flask module
# Flask is the main class we use to create our web application
# render_template is used to generate HTML responses from template files
from flask import Flask, render_template

# Create an instance of the Flask class
# __name__ is a special Python variable that represents the name of the current module
# This helps Flask know where to look for templates and static files
app = Flask(__name__)

# Define a route for the root URL ("/") and optionally for "/home"
# The @app.route decorator tells Flask what URL should trigger our function
# Having both routes means the homepage() function will respond to both "/" and "/home"
@app.route("/")
@app.route("/home")  # optional: support both routes

# Define the view function that will handle requests to the specified routes
# This function will be called when a user visits either "/" or "/home"
def homepage():
    # Render and return the index.html template
    # Flask will look for this file in the 'templates' folder
    # The template can contain dynamic content using Jinja2 syntax
    return render_template("index2.html")

# Check if this script is being run directly (not imported as a module)
# This ensures the server only runs if we execute this file directly
if __name__ == "__main__":
    # Start the Flask development server
    # debug=True enables:
    # - Automatic reloading when code changes
    # - Detailed error messages in the browser
    # - Interactive debugger for troubleshooting
    app.run(debug=True)