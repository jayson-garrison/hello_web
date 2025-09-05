from flask import Flask, request, jsonify

app = Flask(__name__)

# Route for homepage
@app.route("/")
def home():
    return "<h1>Hello World!</h1><p>Welcome to my first Flask server.</p>"

# Route with dynamic path
@app.route("/hello/<name>")
def hello(name):
    return f"<h1>Hello, {name}!</h1>"

# Route with query params
@app.route("/add")
def add():
    a = request.args.get("a", type=int, default=0)
    b = request.args.get("b", type=int, default=0)
    return f"<p>{a} + {b} = {a + b}</p>"

# Route returning JSON (for API use)
@app.route("/api/echo", methods=["POST"])
def echo():
    data = request.json
    return jsonify({"you_sent": data})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=60001)

