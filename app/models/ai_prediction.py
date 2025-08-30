from dataclasses import dataclass
from datetime import datetime

@dataclass
class Prediction:
    indicator: str
    confidence: float
    prediction: str
    impact: str
    timestamp: datetime = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()

# In-memory data storage
predictions = []