lib = {}
#loop for menu
while True:
    print("1. Add book")
    print("2. Search book")
    print("3. Display all books")
    print("4. Issue books")
    print("5. Return books")
    print("6. Count total books")
    print("7. Exit")
    
    #user choice input
    choice = int(input("Enter your choice:"))
    # Add book
    if choice == 1:
     book_id = int(input("Enter book ID:"))
     book_title = input("Enter book title:")
     author_name = input("Enter Author Name:")
    # store book in dictionary
     lib[book_id] = {
         "title": book_title,
         "author": author_name,
         "available": True
     }
     print("Book added successfully")

    elif choice == 2:
        search_id = int(input("Enter Book ID:"))
       #check if book exists
        if search_id in lib:
          print("Book Details:", lib[search_id])
        else:
          print("Book is not found!")
# Display all books
    elif choice == 3:
       if len(lib) == 0:
          print("No Book found")
       else:
        for book_id in lib:
         print("Book_id:",book_id)
         print("Book Title:",lib[book_id]["title"] )
         print("Book Author:", lib[book_id]["author"])
         print("Available", lib[book_id]["available"])
   # Issue Book     
    elif choice == 4:
        book_id = int(input("Enter Book ID: "))
        if book_id not in lib:
            print("Book not found")
        elif not lib[book_id]["available"]:
           print("Book already issued")
        else:
            lib[book_id]["available"] = False
            print("Book issued successfully")
# Return Book
    elif choice == 5:
       book_id = int(input("Enter Book ID: "))
       if book_id not in lib:
          print("Book not found")
       elif lib[book_id]["available"] == True:
         print("Book was not issued")       
       else:
         lib[book_id]["available"] = True
         print("Book returned successfully")  
# Count total books
    elif choice == 6:
       print("Total book:", len(lib))
#Exit program
    elif choice == 7:
       print("Thank you")
       break