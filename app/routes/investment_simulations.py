from flask import Blueprint, jsonify
from app.models.investment import investment_scenarios, InvestmentScenario

investments_bp = Blueprint('investments', __name__)

# Initialize with some sample data
if not investment_scenarios:
    investment_scenarios.extend([
        InvestmentScenario('Conservative', 6.2, 'Low', '60% Bonds, 40% Stocks'),
        InvestmentScenario('Moderate', 8.7, 'Medium', '50% Stocks, 30% Bonds, 20% Alternatives'),
        InvestmentScenario('Aggressive', 12.4, 'High', '80% Stocks, 15% Alternatives, 5% Cash'),
        InvestmentScenario('AI-Optimized', 15.8, 'Dynamic', 'ML-Driven Asset Selection')
    ])

@investments_bp.route('/', methods=['GET'])
def get_investment_scenarios():
    """Get all investment scenarios"""
    data = [{
        'name': item.name,
        'returns': item.returns,
        'risk': item.risk,
        'allocation': item.allocation
    } for item in investment_scenarios]
    
    return jsonify(data)

@investments_bp.route('/portfolio', methods=['GET'])
def get_portfolio_distribution():
    """Get portfolio distribution data"""
    # Sample portfolio distribution
    portfolio_data = [
        {'name': 'Stocks', 'value': 45},
        {'name': 'Bonds', 'value': 25},
        {'name': 'Crypto', 'value': 15},
        {'name': 'Real Estate', 'value': 10},
        {'name': 'Commodities', 'value': 5}
    ]
    
    return jsonify(portfolio_data)