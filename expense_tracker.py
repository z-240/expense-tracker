def show_menu(): # we use a function rather than multiple prints so this can be displayed over and over again.
    print("\n---Expense Tracker---")
    print("1. Add expense")
    print("2. View expenses")
    print("3. Show total spending")
    print("4. Exit")

expenses = []

def add_expense():
     name = input("Enter expense name: ")
     amount = float(input("Enter expense amount: "))
     if amount <= 0:
         print("Amount cannot be zero or negative. Please enter a valid amount.")
         return
     else:
        expense = {
            "name": name,
            "amount": amount
        }
        expenses.append(expense)
        print("Expense added successfully!")

def view_expenses():
    if not expenses:
        print("There are no expenses to display.")
    else:
        print("\nExpenses:")
        for expense in expenses:
            print(f"- {expense['name']}: £{expense['amount']:.2f}")

def show_total_spending():
    total = sum(expense['amount'] for expense in expenses)
    print(f"\nTotal spending: £{total:.2f}")


while True:
    show_menu()
    choice = input("Choose an option: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        show_total_spending()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid option. Please choose 1, 2, 3, or 4.")