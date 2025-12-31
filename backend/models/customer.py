class Customer:
    def __init__(self, username, password, account):
        self.username = username
        self.password = password
        self.account = account  # Composition: Customer has an Account
        