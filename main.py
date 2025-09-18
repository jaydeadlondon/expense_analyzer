from expense_manager import ExpenseManager

def main():
    print("=== Анализатор расходов ===")
    
    manager = ExpenseManager("data/expenses.csv")
    
    while True:
        print("\n1. Показать все расходы")
        print("2. Добавить расход")
        print("3. Статистика по категориям")
        print("4. Расходы за период")
        print("5. Выход")
        
        choice = input("\nВыберите действие (1-5): ")
        
        if choice == "1":
            manager.show_all_expenses()
        elif choice == "2":
            manager.add_expense()
        elif choice == "3":
            manager.show_category_stats()
        elif choice == "4":
            manager.show_period_expenses()
        elif choice == "5":
            print("До свидания!")
            break
        else:
            print("Неверный выбор!")

if __name__ == "__main__":
    main()