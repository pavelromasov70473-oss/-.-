import tkinter as tk
from tkinter import ttk, messagebox
import json
from datetime import datetime
import os

class ExpenseTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Expense Tracker")
        self.filename = "expenses.json"
        
        # Переменные для ввода
        self.amount_var = tk.StringVar()
        self.category_var = tk.StringVar()
        self.date_var = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))

        # GUI Элементы
        tk.Label(root, text="Сумма:").grid(row=0, column=0, padx=10, pady=5)
        tk.Entry(root, textvariable=self.amount_var).grid(row=0, column=1, padx=10, pady=5)

        tk.Label(root, text="Категория:").grid(row=1, column=0, padx=10, pady=5)
        self.category_cb = ttk.Combobox(root, textvariable=self.category_var)
        self.category_cb['values'] = ("Еда", "Транспорт", "Развлечения", "Жилье", "Прочее")
        self.category_cb.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(root, text="Дата (ГГГГ-ММ-ДД):").grid(row=2, column=0, padx=10, pady=5)
        tk.Entry(root, textvariable=self.date_var).grid(row=2, column=1, padx=10, pady=5)

        tk.Button(root, text="Добавить расход", command=self.add_expense).grid(row=3, column=0, columnspan=2, pady=10)
        
        self.total_label = tk.Label(root, text="Итого: 0.00", font=('Arial', 12, 'bold'))
        self.total_label.grid(row=4, column=0, columnspan=2, pady=10)

        self.update_total()

    def load_data(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []

    def save_data(self, data):
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def add_expense(self):
        try:
            amount = float(self.amount_var.get())
            category = self.category_var.get()
            date = self.date_var.get()

            if not category:
                raise ValueError("Выберите категорию")

            new_expense = {
                "amount": amount,
                "category": category,
                "date": date
            }

            data = self.load_data()
            data.append(new_expense)
            self.save_data(data)
            
            self.amount_var.set("")
            self.update_total()
            messagebox.showinfo("Успех", "Расход добавлен!")
        except ValueError as e:
            messagebox.showerror("Ошибка", f"Некорректный ввод: {e}")

    def update_total(self):
        data = self.load_data()
        total = sum(item['amount'] for item in data)
        self.total_label.config(text=f"Итого: {total:.2f}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTracker(root)
    root.mainloop()
