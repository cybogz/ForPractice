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

category_totals = {}

expenses = []
total_spending = 0

expenses.append(my_expenses)
expenses.append(another_expense)

for expense in expenses:
    print(f"{expense['description']} - ${expense['amount']:.2f} - {expense['category']}")

    total_spending += expense['amount']

print(f"Total Spending: ${total_spending:.2f}")