# Create an empty list to store all our expense dictionaries
expenses = []

print("Welcome to your Personal Expense Tracker!")

# A 'while True' loop keeps the menu running until we explicitly tell it to 'break'
while True:
    print("1. Add an expense")
    print("2. View all expenses")
    print("3. Show total spent")
    print("4. Exit")
    print("="*25)
    
    choice = input("What would you like to do? (1-4): ")
    
    # OPTION 1: Add a new expense
    if choice == '1':
        description = input("What did you buy? ")
        # float() instead of int() so you can enter decimals (like 0.99)
        amount = float(input("How much did it cost? taka")) 
        
        # Save the data as a dictionary and append it to our list
        expense_entry = {"item": description, "cost": amount}
        expenses.append(expense_entry)
        
        print(f"✅ Added: {description} for taka{amount}")
        
    # OPTION 2: View the list
    elif choice == '2':
        if len(expenses) == 0:
            print("You haven't added any expenses yet!")
        else:
            print("\n--- Your Expenses ---")
            for entry in expenses:
                print(f"- {entry['item']}: taka{entry['cost']}")
                
    # OPTION 3: Calculate the total
    elif choice == '3':
        total = 0
        # Loop through every expense and add the cost to our total variable
        for entry in expenses:
            total += entry['cost']
        print(f"\n💸 Total amount spent: taka{total}")
        
    # OPTION 4: Exit the program
    elif choice == '4':
        print("Goodbye! Thanks for tracking your expenses.")
        break  # This stops the 'while True' loop completely
        
    # CATCH-ALL: If they type something other than 1, 2, 3, or 4
    else:
        print("Invalid choice. Please pick a number from 1 to 4.")