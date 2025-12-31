from datetime import datetime

class Transaction:
    def __init__(self, sender, receiver, amount, transaction_type):
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.sender = sender
        self.receiver = receiver
        self.amount = amount
        self.transaction_type = transaction_type

    def __str__(self):
        return f"[{self.timestamp}] {self.transaction_type}: ${self.amount} from {self.sender} to {self.receiver}"