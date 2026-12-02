print("Welcome to the Daily Expense Tracker!")
print()

print("""Menu:
1. Add a new expense
2. View all expenses
3. Calculate total and average expense
4. Clear all expenses
5. Exit""")

expenses = []
Total = 0

while True: 
    choice = input("Enter your choice: " ) 
    if choice == "1":
        amount = float(input("Enter expense: "))
        expenses.append(amount)
        print("Expense added successfully!")
    elif choice == "2":
        if len(expenses) == 0:
             print("No expenses recorded yet.")
        else:
             print("Your expenses:")
             for i in range(len(expenses)):
                print(f"{i + 1}. {expenses[i]}")
    elif choice == "3":
        if len(expenses) == 0:
              print("No expenses recorded yet.")
        else:
            for amount in expenses:
                Total += amount
                average = Total / len(expenses)
            print("Total expenses:", Total)
            print("Average expense:", average)
    elif choice == "4":
         expenses = []
         print("All expenses cleared.")   
    elif choice == "5":
            print("Exiting the Daily Expense Tracker. Goodbye!")
            break
    else:
        print("Invalid choice. Please try again.")



