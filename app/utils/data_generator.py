import random
from app.models.economic_data import EconomicIndicator, economic_data
from app.models.ai_prediction import Prediction, predictions

def generate_economic_data(count):
    """Generate simulated economic data"""
    new_data = []
    start_day = economic_data[-1].day + 1 if economic_data else 1
    
    for i in range(count):
        day = start_day + i
        base_value = 100 + (i * 0.5)  # Slight upward trend over time
        gdp = base_value + random.random() * 10
        inflation = 2.5 + (i * 0.01) + random.random() * 0.5  # Slight inflation increase
        unemployment = 4.2 - (i * 0.01) + random.random() * 0.3  # Slight unemployment decrease
        stock_index = 4500 + (i * 5) + random.random() * 50  # Upward trend in stock market
        
        indicator = EconomicIndicator(
            day=day,
            gdp=round(gdp, 2),
            inflation=round(inflation, 2),
            unemployment=round(unemployment, 2),
            stock_index=round(stock_index, 2)
        )
        
        economic_data.append(indicator)
        new_data.append(indicator)
    
    return new_data

def generate_predictions(count, special_analysis=False):
    """Generate AI predictions"""
    new_predictions = []
    
    if special_analysis:
        # Special predictions for deep analysis
        special_preds = [
            Prediction('Market Crash Risk', 92, 'Low Risk', 'Critical'),
            Prediction('Inflation Surge', 88, 'Moderate', 'High'),
            Prediction('Employment Recovery', 94, 'Strong', 'Medium')
        ]
        predictions.extend(special_preds)
        return special_preds
    
    indicators = ['GDP Growth', 'Market Volatility', 'Currency Stability', 'Trade Balance']
    impacts = ['High', 'Medium', 'Critical']
    
    for i in range(count):
        prediction = Prediction(
            indicator=random.choice(indicators),
            confidence=round(85 + random.random() * 12, 1),
            prediction='Bullish' if random.random() > 0.5 else 'Bearish',
            impact=random.choice(impacts)
        )
        
        predictions.append(prediction)
        new_predictions.append(prediction)
    
    return new_predictions