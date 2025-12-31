import tkinter as tk
from backend.services.bank_service import BankService
from frontend.login_ui import LoginWindow
from frontend.dashboard_ui import DashboardWindow
from frontend.transfer_ui import TransferWindow

class AppController:
    def __init__(self):
        self.root = tk.Tk()
        self.root.geometry("400x500")
        self.service = BankService()
        self.show_login()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_login(self):
        self.clear_screen()
        LoginWindow(self.root, self.service, self.show_dashboard)

    def show_dashboard(self):
        self.clear_screen()
        DashboardWindow(self.root, self.service, self.show_transfer)

    def show_transfer(self):
        self.clear_screen()
        TransferWindow(self.root, self.service, self.show_dashboard)

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = AppController()
    app.run()