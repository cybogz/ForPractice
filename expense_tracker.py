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

expenses = []
total_spending = 0

expenses.append(my_expenses)
expenses.append(another_expense)

for expense in expenses:
    print(f"{expense['description']} - ${expense['amount']} - {expense['category']}")