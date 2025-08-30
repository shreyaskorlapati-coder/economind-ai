from flask import Blueprint, jsonify
from app.models.economic_data import economic_data, EconomicIndicator
from app.utils.data_generator import generate_economic_data

economic_data_bp = Blueprint('economic_data', __name__)

@economic_data_bp.route('/', methods=['GET'])
def get_economic_data():
    """Get all economic data"""
    if not economic_data:
        # Generate initial data if empty
        generate_economic_data(30)
    
    # Convert to dict for JSON serialization
    data = [{
        'day': item.day,
        'gdp': item.gdp,
        'inflation': item.inflation,
        'unemployment': item.unemployment,
        'stockIndex': item.stock_index,
        'timestamp': item.timestamp.isoformat()
    } for item in economic_data]
    
    return jsonify(data)

@economic_data_bp.route('/latest', methods=['GET'])
def get_latest_economic_data():
    """Get the latest economic data point"""
    if not economic_data:
        generate_economic_data(1)
    
    latest = economic_data[-1]
    return jsonify({
        'day': latest.day,
        'gdp': latest.gdp,
        'inflation': latest.inflation,
        'unemployment': latest.unemployment,
        'stockIndex': latest.stock_index,
        'timestamp': latest.timestamp.isoformat()
    })

@economic_data_bp.route('/generate/<int:count>', methods=['POST'])
def generate_new_economic_data(count):
    """Generate new economic data points"""
    new_data = generate_economic_data(count)
    return jsonify({
        'message': f'Generated {count} new data points',
        'count': len(new_data)
    })