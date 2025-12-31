import tkinter as tk
from tkinter import messagebox

class LoginWindow:
    def __init__(self, root, bank_service, on_login_success):
        self.root = root
        self.bank_service = bank_service
        self.on_login_success = on_login_success
        
        self.root.title("Banking Login")
        self.root.geometry("300x200")

        tk.Label(root, text="Username").pack()
        self.user_entry = tk.Entry(root)
        self.user_entry.pack()

        tk.Label(root, text="Password").pack()
        self.pass_entry = tk.Entry(root, show="*")
        self.pass_entry.pack()

        tk.Button(root, text="Login", command=self.login).pack(pady=10)

    def login(self):
        u, p = self.user_entry.get(), self.pass_entry.get()
        if self.bank_service.authenticate(u, p):
            self.on_login_success()
        else:
            messagebox.showerror("Error", "Invalid Credentials")