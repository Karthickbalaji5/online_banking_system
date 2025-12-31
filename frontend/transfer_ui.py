import tkinter as tk
from tkinter import messagebox
from backend.utils.validators import is_valid_amount

class TransferWindow:
    def __init__(self, root, bank_service, on_back):
        self.root = root
        self.bank_service = bank_service
        self.on_back = on_back
        
        tk.Label(root, text="Transfer Funds", font=('Arial', 12, 'bold')).pack(pady=10)

        tk.Label(root, text="Recipient Username:").pack()
        self.target_entry = tk.Entry(root)
        self.target_entry.pack()

        tk.Label(root, text="Amount ($):").pack()
        self.amount_entry = tk.Entry(root)
        self.amount_entry.pack()

        tk.Button(root, text="Confirm Transfer", bg="green", fg="white", command=self.execute_transfer).pack(pady=10)
        tk.Button(root, text="Cancel", command=self.on_back).pack()

    def execute_transfer(self):
        target = self.target_entry.get()
        amount_str = self.amount_entry.get()

        if not is_valid_amount(amount_str):
            messagebox.showerror("Error", "Invalid amount entered.")
            return

        amount = float(amount_str)
        if self.bank_service.transfer(target, amount):
            messagebox.showinfo("Success", f"Successfully transferred ${amount} to {target}")
            self.on_back()
        else:
            messagebox.showerror("Error", "Transfer failed. Check balance or recipient username.")