from dataclasses import dataclass
from datetime import datetime

@dataclass
class EconomicIndicator:
    day: int
    gdp: float
    inflation: float
    unemployment: float
    stock_index: float
    timestamp: datetime = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()

# In-memory data storage
economic_data = []