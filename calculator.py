while True:
   print("1. Addition")
   print("2. Substraction")
   print("3. Multiplication")
   print("4. Division")
   print("5. Exit")

   try:
      num1 = int(input("Enter number:"))
      num2 = int(input("Enter number2:"))
    
      choice = int(input("Enter your choice:"))
    
      if choice == 1:
        print("Addition is:", num1+num2)
      elif choice == 2:
         print("Substraction is:", num1 - num2)
      elif choice == 3:
         print("Multiplication is:", num1 * num2)
      elif choice == 4:
         print("Division is:", num1 / num2)
      elif choice == 5:
         print("Exit")
         break
      else:
         print("Invalid choice!")

   except ValueError:
      print("Please enter valid number")

   except ZeroDivisionError:
      print("Division by zero is not allowed")

   finally:
      print("Operation attempted.")

