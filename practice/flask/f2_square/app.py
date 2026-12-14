from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Home</h1>
    <p>Welcome to Square Calculator!</p>
    <a href="/square/7">Calculate Square</a>
    """

@app.route("/square/<int:number>")
def square(number):
    result = number * number
    return f"""
    <h1>Square Calculator</h1>
    <p>{number} x {number} = {result}</p>
    <a href="/">Home</a>
    """

if __name__ == "__main__":
    app.run(debug=True, port=8000)