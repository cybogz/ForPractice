import json
import argparse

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

def parse_arguments():
    """Command line argument parser"""
    
    parser = argparse.ArgumentParser(description= "Personal Expense Tracker - Manage and review your expenses") #creates the parser

    parser.add_argument("--add", action="store_true", help="Add a new expense")
    parser.add_argument("--report", action="store_true", help="Display a report of your expenses")
    parser.add_argument("--delete", action="store_true", help="Deletes an existing expense from the list")

    args = parser.parse_args() #reads command-line arguments and stores them in args

    return args

def delete_expense(expenses):
    """Deletes an expense from the list"""
    
    if not expenses:
        print("There are no expenses to delete")
        return
    
    for index, expense in enumerate(expenses):
        print(f"{index + 1}. {expense['description']} - ${expense['amount']:.2f} - {expense['category']}")

    while True:
        try:
            selection = int(input("Please enter the number of the expense you want deleted: "))
            
            if selection > 0 and selection <= len(expenses):
            
                expense_index = selection - 1 # Getting the 0 based index
                removed_expense = expenses.pop(expense_index) # deletes the selected index (removes the selected dictionary entery)
        
                print(f"{removed_expense['description']} has been successfully deleted!")
                
                break
            else:
                print("Invalid selection. Please choose a number from the list")
        except ValueError:
            print("Please enter a valid number in the list")

    