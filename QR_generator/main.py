from gui.app import BillingApp
from database.setup_db import setup_database
import tkinter as tk

if __name__ == "__main__":
    setup_database()
    root = tk.Tk()
    app = BillingApp(root)
    root.mainloop()
