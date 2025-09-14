from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index2.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        message = request.form.get('message')
        #return f"Thanks {name}, we received your message: {message}"
         # Pass data via query string (or use session/DB)
        return render_template("thankyou.html", name=name, message=message)
    return render_template('contact.html')

@app.route('/profile/<username>')
def profile(username):
    return render_template('profile.html', username=username)

@app.route("/thankyou")
def thankyou():
    name = request.args.get("name", "Guest")
    return f"<h2>Thanks {name}, your message has been received!</h2>"

if __name__ == "__main__":
    app.run(debug=True)
