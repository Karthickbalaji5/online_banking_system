from backend.models.account import Account
from backend.models.customer import Customer
from backend.models.transaction import Transaction # New Import

class BankService:
    def __init__(self):
        self.users = {
            "admin": Customer("admin", "1234", Account("ACC001", 1000)),
            "user1": Customer("user1", "pass", Account("ACC002", 500))
        }
        # Dictionary to store a list of transactions per username
        self.history = {"admin": [], "user1": []} 
        self.current_session = None

    def authenticate(self, username, password):
        user = self.users.get(username)
        if user and user.password == password:
            self.current_session = user
            return True
        return False

    def transfer(self, target_username, amount):
        target_user = self.users.get(target_username)
        sender = self.current_session
        
        if target_user and sender.account.withdraw(amount):
            target_user.account.deposit(amount)
            
            # Create transaction record
            record = Transaction(sender.username, target_username, amount, "TRANSFER")
            
            # Add to both users' history
            self.history[sender.username].append(record)
            self.history