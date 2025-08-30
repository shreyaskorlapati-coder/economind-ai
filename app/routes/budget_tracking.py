from flask import Blueprint, jsonify
from app.models.budget import budget_data, BudgetCategory

budget_bp = Blueprint('budget', __name__)

# Initialize with some sample data
if not budget_data:
    budget_data.extend([
        BudgetCategory('Government', 2400, 2200, 92),
        BudgetCategory('Infrastructure', 1800, 1650, 88),
        BudgetCategory('Education', 1200, 1150, 96),
        BudgetCategory('Healthcare', 2000, 1900, 85),
        BudgetCategory('Defense', 1500, 1480, 99)
    ])

@budget_bp.route('/', methods=['GET'])
def get_budget_data():
    """Get all budget data"""
    data = [{
        'category': item.category,
        'allocated': item.allocated,
        'spent': item.spent,
        'efficiency': item.efficiency
    } for item in budget_data]
    
    return jsonify(data)

@budget_bp.route('/efficiency', methods=['GET'])
def get_budget_efficiency():
    """Get budget efficiency scores"""
    data = [{
        'category': item.category,
        'efficiency': item.efficiency
    } for item in budget_data]
    
    return jsonify(data)