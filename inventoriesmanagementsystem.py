inventory = {}
while True:
    print("1. Add Item")
    print("2. View Items")
    print("3. Search Item")
    print("4. Update Quantity")
    print("5. Remove Item")
    print("6. Exit")

    choice = int(input("Enter choice: "))
    if choice == 1:
        item_id = input("Enter Item ID: ")
        name = input("Enter Item Name: ")
        category = input("Enter Category: ")
        quantity = int(input("Enter Quantity: "))
        inventory[item_id] = {
            "name": name,
            "category": category,
            "quantity": quantity
        }
        print("Item added successfully!")

    elif choice == 2:
        if len(inventory) == 0:
            print("No items found!")
        else:
            for item_id, details in inventory.items():
                print("ID:", item_id)
                print("Name:", details["name"])
                print("Category:", details["category"])
                print("Quantity:", details["quantity"])

     # 3. Search Item
    elif choice == 3:
        search_id = input("Enter Item ID to search: ")
        if search_id in inventory:
            print("Item Found!")
            print(inventory[search_id])
        else:
            print("Item not found!")
    # 4. Update Quantity
    elif choice == 4:
        item_id = input("Enter Item ID: ")
        if item_id in inventory:
            new_qty = int(input("Enter new quantity: "))
            inventory[item_id]["quantity"] = new_qty
            print("Quantity updated!")
        else:
            print("Item not found!")
    # 5. Remove Item
    elif choice == 5:
        item_id = input("Enter Item ID to remove: ")
        if item_id in inventory:
            del inventory[item_id]
            print("Item removed!")
        else:
            print("Item not found!")
    # 6. Exit
    elif choice == 6:
        print("Exiting program...")
        break
    else:
        print("Invalid choice!")