from dataclasses import dataclass

@dataclass
class InvestmentScenario:
    name: str
    returns: float
    risk: str
    allocation: str

# In-memory data storage
investment_scenarios = []