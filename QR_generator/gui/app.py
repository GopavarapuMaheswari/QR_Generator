import tkinter as tk
from tkinter import messagebox
import sqlite3
import os
from qr.scanner import scan_qr_from_camera
from utils.helpers import generate_receipt

class BillingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart QR Billing System")
        self.total = 0.0
        self.items = []

        self.label = tk.Label(root, text="Enter QR Code:")
        self.label.pack(pady=5)

        self.entry = tk.Entry(root, width=30)
        self.entry.pack(pady=5)

        self.button = tk.Button(root, text="Add Product", command=self.scan_product)
        self.button.pack(pady=5)

        self.scan_button = tk.Button(root, text="Scan from Camera", command=self.scan_from_camera)
        self.scan_button.pack(pady=5)

        self.receipt_button = tk.Button(root, text="Print Receipt", command=self.print_receipt)
        self.receipt_button.pack(pady=5)

        self.total_label = tk.Label(root, text="Total: €0.00", font=("Arial", 14))
        self.total_label.pack(pady=10)

    def scan_product(self):
        qr_code = self.entry.get().strip()
        if not qr_code:
            messagebox.showwarning("Input Error", "Please enter a QR code.")
            return

        db_path = os.path.join(os.path.dirname(__file__), "../database/store.db")
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT name, price FROM products WHERE qr_code=?", (qr_code,))
        result = cursor.fetchone()
        conn.close()

        if result:
            name, price = result
            self.total += price
            self.items.append((name, price))
            messagebox.showinfo("Product Added", f"{name} - €{price:.2f}")
            self.total_label.config(text=f"Total: €{self.total:.2f}")
            self.entry.delete(0, tk.END)
        else:
            messagebox.showerror("Not Found", "Product not found in database.")

    def scan_from_camera(self):
        qr_code = scan_qr_from_camera()
        if qr_code:
            self.entry.delete(0, tk.END)
            self.entry.insert(0, qr_code)
            self.scan_product()
        else:
            messagebox.showwarning("Scan Failed", "No QR code detected.")

    def print_receipt(self):
        if not self.items:
            messagebox.showinfo("Receipt", "No items scanned.")
            return
        receipt = generate_receipt(self.items, self.total)
        messagebox.showinfo("Receipt", receipt)


