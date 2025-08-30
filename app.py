from flask import Flask, jsonify
from flask_cors import CORS

def create_app():
    app = Flask(__name__)
    CORS(app)

    @app.route('/')
    def index():
        return jsonify({"message": "EconoMind AI Backend API", "version": "1.0"})

    return app

if __name__ == '__main__':
    print("Starting Flask server...")  # Add this line
    app = create_app()
    app.run(debug=True, port=5000)