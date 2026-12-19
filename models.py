class Expense:
    def __init__(self, title, amount):
        title = title.strip()
        if not title:
            raise ValueError("Title cannot be empty")
        amount = float(amount)
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")
        self.title = title
        self.amount = amount

    def to_dict(self):
        return {"title": self.title, "amount": self.amount}

    def __str__(self):
        return f"{self.title} - {self.amount}"