from dataclasses import dataclass

@dataclass
class BudgetCategory:
    category: str
    allocated: float
    spent: float
    efficiency: float

# In-memory data storage
budget_data = []