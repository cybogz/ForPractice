import expense_functions


def main():

    args = expense_functions.parse_arguments()

    if not (args.add or args.report or args.delete):
        print("Please specify an action. Use --help to see available commands.")
        return #end the program immediately after
    
    continue_adding = "yes"
    expenses, load_success = expense_functions.load_expenses()

    if args.add:
        while continue_adding == "yes":
            
            my_expense = expense_functions.add_expenses()
            expenses.append(my_expense)
            
            while True:
                continue_adding = input("\nWould you like to add a new expense? (yes/no): ").lower()
            
                if continue_adding == "yes" or continue_adding == "no":
                    break
                else:
                    print("Invalid input. Please enter yes or no")

    if args.delete:
        expense_functions.delete_expense(expenses)
    
    if args.add or args.delete:
        if load_success:
            expense_functions.save_expenses(expenses)
        else: #will let you know you have a corrupted json file and start with an empty list but will not save
            print("Your JSON file has invalid data and will start with a new list")
    
    if args.report:
        total_spending = expense_functions.calculate_total(expenses)
        category_totals = expense_functions.calculate_by_category(expenses)
        expense_functions.display_expenses(expenses)

        print("\nCategory Spending: ")
        for category, total in category_totals.items():
            print(f"{category}: ${total:.2f}")

        print(f"\nTotal Spending: ${total_spending:.2f}")


if __name__ == "__main__":   #makes sure that all the functions only run when we execute main
    main()