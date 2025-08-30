from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello, Flask!"

if __name__ == '__main__':
    print("Starting minimal Flask server...")
    app.run(debug=True, port=5000)