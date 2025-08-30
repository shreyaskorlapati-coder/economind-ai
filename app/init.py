from flask import Flask
from flask_cors import CORS
from app.routes.economic_data import economic_data_bp
from app.routes.ai_predictions import predictions_bp
from app.routes.budget_tracking import budget_bp
from app.routes.investment_simulations import investments_bp

def create_app():
    app = Flask(__name__)
    CORS(app)  # Enable CORS for all routes

    # Register blueprints
    app.register_blueprint(economic_data_bp, url_prefix='/api/economic-data')
    app.register_blueprint(predictions_bp, url_prefix='/api/predictions')
    app.register_blueprint(budget_bp, url_prefix='/api/budget')
    app.register_blueprint(investments_bp, url_prefix='/api/investments')

    return app