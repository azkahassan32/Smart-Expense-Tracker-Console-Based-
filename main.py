from core.expense import Expenses
import sys

print("Welcome to our Smart Expense Tracker")

def exit_program():
    print("Good Bye!")
    sys.exit()

while True:
    try:
        choice = int(input(
            "\nSelect one option:\n"
            "1- Add Expense\n"
            "2- Add Recurring Expense\n"
            "3- Exit\n"
        ))
    except ValueError:
        print("Please enter a valid number.")
        continue

    expense = Expenses()

    if choice == 1:
        description = input("Enter expense description: ")
        amount = int(input("Enter expense amount: "))
        expense.saveexpense(description, amount)

    elif choice == 2:
        rdescription = input("Enter recurring expense description: ")
        ramount = int(input("Enter recurring expense amount: "))
        rfrequency = input("Enter frequency (daily / weekly / monthly): ")
        expense.save_recurring_expense(rdescription, ramount, rfrequency)

    elif choice == 3:
        exit_program()
