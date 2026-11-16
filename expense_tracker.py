def add_expenses():
    description = input("Enter description: ")
    category = input("Enter category: ")
    
    while True:
        try:
            amount = float(input("Enter amount: "))
            break
        except ValueError:
            print("Invalid amount. Please enter a number")
           

    expense = {
        "description": description,
        "amount": amount,
        "category": category
    }

    return expense

category_totals = {}
continue_adding = "yes"
expenses = []
total_spending = 0

while continue_adding == "yes":
    
    my_expense = add_expenses()
    expenses.append(my_expense)
    
    while True:
        continue_adding = input("Would you like to add a new expense? (yes/no): ").lower()
        if continue_adding == "yes" or continue_adding == "no":
            break
        else:
            print("Invalid input. Please enter yes or no")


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