import json

def add_expenses():
    """Collects and validates expense information"""
    
    description = input("Enter description: ")
    category = input("Enter category: ")
    
    while True:
        
        try:
            amount = float(input("Enter amount: "))
            
            if amount > 0:
                break
            else:
                print("Please enter a positive number")
        except ValueError:
            print("Invalid amount. Please enter a number")
           
    expense = {
        "description": description,
        "amount": amount,
        "category": category
    }

    return expense

def calculate_total(expenses):
    """Calculates overall spending"""
    
    total_spending = 0

    for expense in expenses:
        total_spending += expense['amount']

    return total_spending

def calculate_by_category(expenses):
    """Groups spending by category"""
    
    category_totals = {}

    for expense in expenses:
        category = expense['category']

        if category in category_totals:
            category_totals[category] += expense['amount']
        else:
            category_totals[category] = expense['amount']
    return category_totals

def display_expenses(expenses):
    """Displays individual expenses"""
    
    for expense in expenses:
        print(f"{expense['description']} - ${expense['amount']:.2f} - {expense['category']}")

def save_expenses(expenses):
    """Saves expenses to a json file"""
    
    filename = "expenses.json"

    with open(filename, "w") as file: 
        json.dump(expenses, file, indent=4)

def load_expenses():
    """Loads expenses. If expenses list doesnt exist it creates it """
    
    filename = "expenses.json"

    try:
        with open(filename, "r") as file:
            expenses = json.load(file)
    except FileNotFoundError:
        return [], True #we want to return and empty list if there is no json file
    
    except json.JSONDecodeError:
        print("The JSON file contains invalid data. We will start with an empty list")
        return [], False

    return expenses, True

def main():

    continue_adding = "yes"
    expenses, load_success = load_expenses()

    while continue_adding == "yes":
        
        my_expense = add_expenses()
        expenses.append(my_expense)
        
        while True:
            continue_adding = input("\nWould you like to add a new expense? (yes/no): ").lower()
        
            if continue_adding == "yes" or continue_adding == "no":
                break
            else:
                print("Invalid input. Please enter yes or no")

    if load_success:
        save_expenses(expenses)
    else: #will let you know you have a corrupted json file and start with an empty list but will not save
        print("Your JSON file has invalid data and will start with a new list")

    total_spending = calculate_total(expenses)
    category_totals = calculate_by_category(expenses)
    display_expenses(expenses)

    print("\nCategory Spending: ")
    for category, total in category_totals.items():
        print(f"{category}: ${total:.2f}")

    print(f"\nTotal Spending: ${total_spending:.2f}")


if __name__ == "__main__":   #makes sure that all the functions only run when we execute main
    main()