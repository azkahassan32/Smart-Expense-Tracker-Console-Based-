class Expenses:

    def saveexpense(self, description, amount):
        try:
            with open('data/expenses.txt', 'a') as file:
                file.write(f"\nExpense: {description} | Amount: {amount}")
            print("Expense successfully added!")
        except Exception as e:
            print("Error saving expense:", e)

    def save_recurring_expense(self, rdescription, ramount, rfrequency):
        try:
            with open('data/expenses.txt', 'a') as file:
                file.write(
                    f"\nExpense: {rdescription} | Amount: {ramount} | Frequency: {rfrequency}"
                )
            print("Recurring expense successfully added!")
        except Exception as e:
            print("Error saving recurring expense:", e)
