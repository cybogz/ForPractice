def add_expenses():
    description = input("Enter description: ")
    amount = input("Enter amount: ")
    category = input("Enter category: ")

my_expenses = {
    "description": "Lunch",
    "amount": 14.50,
    "category": "Food"
}

another_expense = {
    "description": "Gas",
    "amount": 45.00,
    "category": "Transportation"
}

third_expense = {
    "description": "Coffee",
    "amount": 5.00,
    "category": "Food"
}

category_totals = {}

expenses = []
total_spending = 0

expenses.append(my_expenses)
expenses.append(another_expense)
expenses.append(third_expense)

for expense in expenses:
    print(f"{expense['description']} - ${expense['amount']:.2f} - {expense['category']}")

    total_spending += expense['amount']

    category = expense['category']

    if category in category_totals:
        category_totals[category] += expense['amount']
    else:
        category_totals[category] = expense['amount']

print("\nCategory Spending: ")
for category, total in category_totals.items():
    print(f"{category}: ${total:.2f}")


print(f"\nTotal Spending: ${total_spending:.2f}")