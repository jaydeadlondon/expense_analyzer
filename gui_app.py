# gui_app.py
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from expense_manager import ExpenseManager
from datetime import datetime
from collections import defaultdict

class ExpenseManagerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Анализатор расходов")
        self.root.geometry("800x600")
        
        self.manager = ExpenseManager("data/expenses.csv")
        
        self.create_widgets()
        self.refresh_expenses()
    
    def create_widgets(self):
        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=10)
        
        ttk.Button(button_frame, text="Добавить расход", 
                  command=self.add_expense).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Статистика", 
                  command=self.show_stats).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Обновить", 
                  command=self.refresh_expenses).pack(side=tk.LEFT, padx=5)
        
        columns = ('Дата', 'Категория', 'Сумма', 'Описание')
        self.tree = ttk.Treeview(self.root, columns=columns, show='headings')
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        
        tree_frame = ttk.Frame(self.root)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def refresh_expenses(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        total = 0
        for expense in self.manager.expenses:
            self.tree.insert('', tk.END, values=(
                expense['date'], 
                expense['category'], 
                f"{expense['amount']:.2f}", 
                expense['description']
            ))
            total += expense['amount']
        
        self.root.title(f"Анализатор расходов - Общая сумма: {total:.2f} руб.")
    
    def add_expense(self):
        dialog = AddExpenseDialog(self.root, self.manager)
        if dialog.result:
            self.refresh_expenses()
    
    def show_stats(self):
        StatsWindow(self.root, self.manager)

class AddExpenseDialog:
    def __init__(self, parent, manager):
        self.result = False
        self.manager = manager
        
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Добавить новый расход")
        self.dialog.geometry("350x300")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        self.dialog.resizable(False, False)
        
        self.dialog.update_idletasks()
        x = (self.dialog.winfo_screenwidth() // 2) - (350 // 2)
        y = (self.dialog.winfo_screenheight() // 2) - (300 // 2)
        self.dialog.geometry(f"350x300+{x}+{y}")
        
        self.create_form()
    
    def create_form(self):
        form_frame = ttk.Frame(self.dialog)
        form_frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        ttk.Label(form_frame, text="Дата (YYYY-MM-DD):", font=('Arial', 10)).grid(row=0, column=0, sticky='w', pady=5)
        self.date_entry = ttk.Entry(form_frame, width=25)
        self.date_entry.insert(0, datetime.now().strftime('%Y-%m-%d'))
        self.date_entry.grid(row=0, column=1, pady=5, padx=(10, 0))
        
        ttk.Label(form_frame, text="Категория:", font=('Arial', 10)).grid(row=1, column=0, sticky='w', pady=5)
        self.category_entry = ttk.Entry(form_frame, width=25)
        self.category_entry.grid(row=1, column=1, pady=5, padx=(10, 0))
        
        ttk.Label(form_frame, text="Сумма (руб.):", font=('Arial', 10)).grid(row=2, column=0, sticky='w', pady=5)
        self.amount_entry = ttk.Entry(form_frame, width=25)
        self.amount_entry.grid(row=2, column=1, pady=5, padx=(10, 0))
        
        ttk.Label(form_frame, text="Описание:", font=('Arial', 10)).grid(row=3, column=0, sticky='w', pady=5)
        self.description_entry = ttk.Entry(form_frame, width=25)
        self.description_entry.grid(row=3, column=1, pady=5, padx=(10, 0))
        
        button_frame = ttk.Frame(form_frame)
        button_frame.grid(row=4, column=0, columnspan=2, pady=20)
        
        submit_btn = ttk.Button(button_frame, text="✓ Добавить расход", 
                               command=self.save_expense)
        submit_btn.pack(side=tk.LEFT, padx=10)
        
        cancel_btn = ttk.Button(button_frame, text="✗ Отмена", 
                               command=self.dialog.destroy)
        cancel_btn.pack(side=tk.LEFT, padx=10)
        
        self.dialog.bind('<Return>', lambda event: self.save_expense())
        
        self.category_entry.focus()
    
    def save_expense(self):
        try:
            date = self.date_entry.get().strip()
            category = self.category_entry.get().strip()
            amount_str = self.amount_entry.get().strip()
            description = self.description_entry.get().strip()
            
            if not all([date, category, amount_str, description]):
                messagebox.showwarning("Внимание", "Пожалуйста, заполните все поля!")
                return
            
            try:
                datetime.strptime(date, '%Y-%m-%d')
            except ValueError:
                messagebox.showerror("Ошибка", "Неверный формат даты! Используйте YYYY-MM-DD")
                return
            
            try:
                amount = float(amount_str)
                if amount <= 0:
                    messagebox.showerror("Ошибка", "Сумма должна быть больше нуля!")
                    return
            except ValueError:
                messagebox.showerror("Ошибка", "Неверный формат суммы!")
                return
            
            expense = {
                'date': date,
                'category': category,
                'amount': amount,
                'description': description
            }
            
            self.manager.expenses.append(expense)
            self.manager.save_expenses()
            self.result = True
            self.dialog.destroy()
            messagebox.showinfo("Успех", f"Расход на сумму {amount:.2f} руб. успешно добавлен!")
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка: {str(e)}")

class StatsWindow:
    def __init__(self, parent, manager):
        self.manager = manager
        
        self.window = tk.Toplevel(parent)
        self.window.title("Статистика по категориям")
        self.window.geometry("400x300")
        self.window.transient(parent)
        
        self.create_stats()
    
    def create_stats(self):
        if not self.manager.expenses:
            ttk.Label(self.window, text="Расходов пока нет").pack(pady=20)
            return
        
        ttk.Label(self.window, text="Статистика по категориям", 
                 font=('Arial', 14, 'bold')).pack(pady=10)
        
        columns = ('Категория', 'Сумма')
        stats_tree = ttk.Treeview(self.window, columns=columns, show='headings', height=10)
        
        for col in columns:
            stats_tree.heading(col, text=col)
            stats_tree.column(col, width=150)
        
        stats_tree.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        category_totals = defaultdict(float)
        for expense in self.manager.expenses:
            category_totals[expense['category']] += expense['amount']
        
        total_sum = 0
        for category, total in sorted(category_totals.items()):
            stats_tree.insert('', tk.END, values=(category, f"{total:.2f}"))
            total_sum += total
        
        ttk.Label(self.window, text=f"Общая сумма: {total_sum:.2f} руб.", 
                 font=('Arial', 12, 'bold')).pack(pady=10)

if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseManagerGUI(root)
    root.mainloop()