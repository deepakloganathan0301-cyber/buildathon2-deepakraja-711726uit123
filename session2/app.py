from flask import Flask

app = Flask(__name__)
messages = []

@app.route("/")
def home():
    return "<h1>Hello from Flask! 👋</h1>"
    return "<h2>welcome"

@app.route("/about")
def about():
    return render_template("index.html", messages=messages)

@app.route("/hello/<name>")
def hello(name):
    return f"<h1>Hello, {name}! 👋</h1><a href='/'>Home</a>"
if __name__ == "__main__":
    app.run(debug=True, port=8000)