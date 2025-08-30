from flask import Blueprint, jsonify
from app.models.ai_prediction import predictions, Prediction
from app.utils.data_generator import generate_predictions

predictions_bp = Blueprint('predictions', __name__)

@predictions_bp.route('/', methods=['GET'])
def get_predictions():
    """Get all predictions"""
    if not predictions:
        generate_predictions(8)
    
    # Convert to dict for JSON serialization
    data = [{
        'indicator': item.indicator,
        'confidence': item.confidence,
        'prediction': item.prediction,
        'impact': item.impact,
        'timestamp': item.timestamp.isoformat()
    } for item in predictions]
    
    return jsonify(data)

@predictions_bp.route('/analyze', methods=['POST'])
def run_analysis():
    """Run AI analysis to generate new predictions"""
    # In a real application, this would run actual ML models
    new_predictions = generate_predictions(3, True)
    
    # Add to beginning of list (like unshift in JS)
    for pred in reversed(new_predictions):
        predictions.insert(0, pred)
    
    # Keep only the latest 8 predictions
    while len(predictions) > 8:
        predictions.pop()
    
    return jsonify({
        'message': 'Analysis complete',
        'new_predictions': len(new_predictions),
        'total_predictions': len(predictions)
    })