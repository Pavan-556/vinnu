from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to my Flask Application!"

@app.route('/about')
def about():
    return "This is my first Flask application."

@app.route('/contact')
def contact():
    return "Contact us at example@gmail.com"

if __name__ == '__main__':
    app.run(debug=True)
