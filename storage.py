import json
from models import Expense

def load_expenses(filename="expenses.json"):
    try:
        with open(filename, "r") as f:
            data = json.load(f)
            return [Expense(item["title"], item["amount"]) for item in data]
    except FileNotFoundError:
        return []


def save_expenses(expenses, filename="expenses.json"):
    with open(filename, "w") as f:
        json.dump([e.to_dict() for e in expenses], f, indent=2)