import tkinter as tk

class DashboardWindow:
    def __init__(self, root, bank_service, on_transfer_click):
        self.root = root
        self.bank_service = bank_service
        
        user = bank_service.current_session
        tk.Label(root, text=f"Welcome, {user.username}", font=('Arial', 14)).pack(pady=10)
        
        self.balance_label = tk.Label(root, text=f"Balance: ${user.account.get_balance()}")
        self.balance_label.pack()

        tk.Button(root, text="Transfer Funds", command=on_transfer_click).pack(pady=5)
        
    def refresh(self):
        balance = self.bank_service.current_session.account.get_balance()
        self.balance_label.config(text=f"Balance: ${balance}")