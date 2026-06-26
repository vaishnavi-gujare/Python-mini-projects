# empty dictionary to store expenses
expenses = {}
#variable to generate expenses id
exp_id = 1
#main menu
while True:
    #diplay options
    print("1. Add expenses")
    print("2. View all expenses")
    print("3. calculate total expenses")
    print("4. Search expenses by category")
    print("5. Remove expenses")
    print("6. Show unique categories")
    print("7. Exit")
#take user choice 
    choice = int(input("Enter your choice: "))
# add new expense
    if choice == 1:
         #expense detail from user
         category = input("Enter category:")
         amount = float(input("Enter amount:"))
         #store expense in dictionary using expense id
         expenses[exp_id] = { 
              "cate": category,
              "amo": amount
          }
         #Iincrease expense id for next entry
         exp_id += 1
         print("Expense added successfully!")
   #view all expenses 
    elif choice == 2:
         #check if expenses exist
         if expenses:
           #display all expenses record
           for key, value in expenses.items():
                print("ID", key),
                print("Category", value["cate"]),
                print("Amount", value["amo"])
         else:
             print("NO expenses found!")
#calculate total expense
    elif choice == 3:
#variable to store total amount
        total = 0
        #add all expense amount
        for value in expenses.values():
            total = total + value["amo"]
        print("Total Expenses:", total)
# search expense by category
    elif choice == 4:
      search = input("Enter category: ")
      #store matching records
      result = []
      # Find matching category
      for key, value in expenses.items():
        if search == value["cate"]:
            result.append((key, value))
             # Display search result
        if result:
         for key, value in result:
            print("ID:", key)
            print("Category:", value["cate"])
            print("Amount:", value["amo"])
        else:
            print("Category not found")
# Remove an expense
    elif choice == 5:
        remove_id = int(input("Enter Expense ID: "))
 # Check if expense exists

        if remove_id in expenses:
            del expenses[remove_id]
            print("Expense removed successfully!")
        else:
         print("expense not found")
# Show unique expense categories
    elif choice == 6:
         # Create empty set
        categories = set()
        # Add categories to set
        for value in expenses.values():
            categories.add(value["cate"])
        print("Categories:", categories) 
    # Exit the program
    elif choice == 7:
        print("Exit")
        break