import csv
import os
from datetime import datetime
from collections import defaultdict

class ExpenseManager:
    def __init__(self, csv_file):
        self.csv_file = csv_file
        self.expenses = []
        self.load_expenses()
        
    def load_expenses(self):
        try:
            with open(self.csv_file, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                self.expenses = list(reader)
                
                for expense in self.expenses:
                    expense['amount'] = float(expense['amount'])
                print(f"Загружено {len(self.expenses)} расходов")
                
        except FileNotFoundError:
            print(f"Файл {self.csv_file} не найден")
            self.expenses = []
            self.create_csv_file()
        except Exception as e:
            print(f"Ошибка при загрузке расходов: {e}")
            self.expenses = []
            
    def create_csv_file(self):
        os.makedirs(os.path.dirname(self.csv_file), exist_ok=True)
        with open(self.csv_file, 'w', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['date', 'category', 'amount', 'description'])
            
    def save_expenses(self):
        try:
            with open(self.csv_file, 'w', encoding='utf-8') as file:
                if self.expenses:
                    fieldnames = ['date', 'category', 'amount', 'description']
                    writer = csv.DictWriter(file, fieldnames=fieldnames, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)
                    writer.writeheader()
                    writer.writerows(self.expenses)
                print ("Данные сохранены")
                
        except Exception as e:
            print(f"Ошибка при сохранении данных: {e}")
            
    def show_all_expenses(self):
        if not self.expenses:
            print ("Расходов пока нет")
            return
        
        print("\n=== Все расходы ===")
        print(f"{'Дата':<12} {'Категория':<15} {'Сумма':<10} {'Описание'}")
        print("-" * 60)
        
        total = 0
        for expense in self.expenses:
            print(f"{expense['date']:<12} {expense['category']:<15} "
                  f"{expense['amount']:<10.2f} {expense['description']}")
            total += expense['amount']     
            
        print("-" * 60)
        print(f"Общая сумма: {total:.2f} руб.")
        
    def add_expense(self):
        print ("\n=== Добавление расхода ===")
        date = input("Введите дату расхода (YYYY-MM-DD): ")
        category = input("Введите категорию расхода: ")
        amount = float(input("Введите сумму расхода: "))
        description = input("Введите описание расхода: ")
        self.expenses.append({'date': date, 'category': category, 'amount': amount, 'description': description})
        self.save_expenses()
        print("Расход успешно добавлен!")
        
    def show_category_stats(self):
        if not self.expenses:
            print ("Расходов пока нет")
            return
            
        print("\n=== Статистика по категориям ===")
        print(f"{'Категория':<15} {'Сумма':<10}")
        print("-" * 30)
        
        category_totals = defaultdict(float)
        for expense in self.expenses:
            category_totals[expense['category']] += expense['amount']
            
        for category, total in category_totals.items():
            print(f"{category:<15} {total:<10.2f}")
        print("-" * 30)
        print(f"Общая сумма: {sum(category_totals.values()):.2f} руб.")
        
    def show_period_expenses(self):
        if not self.expenses:
            print ("Расходов пока нет")
            return
            
        print("\n=== Расходы за период ===")
        start_date = input("Введите начальную дату (YYYY-MM-DD): ")
        end_date = input("Введите конечную дату (YYYY-MM-DD): ")
        
        try:
            start_date = datetime.strptime(start_date, '%Y-%m-%d')
            end_date = datetime.strptime(end_date, '%Y-%m-%d')
            
            filtered_expenses = [expense for expense in self.expenses if start_date <= datetime.strptime(expense['date'], '%Y-%m-%d') <= end_date]
            
            if not filtered_expenses:
                print("Расходов за этот период нет")
                return
            
            print("\n=== Расходы за период ===")
            print(f"{'Дата':<12} {'Категория':<15} {'Сумма':<10} {'Описание'}")
            print("-" * 60)
            
            total = 0
            for expense in filtered_expenses:
                print(f"{expense['date']:<12} {expense['category']:<15} "
                    f"{expense['amount']:<10.2f} {expense['description']}")
        
        except Exception as e:
            print(f"Ошибка при выводе расходов за период: {e}")
            
    def show_expense_details(self, expense_id):
        if not self.expenses:
            print ("Расходов пока нет")
            return
            
        if expense_id < 0 or expense_id >= len(self.expenses):
            print("Неверный номер расхода")
            return
            
        expense = self.expenses[expense_id]
        print("\n=== Детальная информация о расходе ===")
        print(f"Дата: {expense['date']}")
        print(f"Категория: {expense['category']}")
        print(f"Сумма: {expense['amount']:.2f} руб.")
        print(f"Описание: {expense['description']}")
        