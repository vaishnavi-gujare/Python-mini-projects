# Student Management System
#create empty dictionary to store data of student
students = {}
def add_student(): #create a add function to add student
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    marks = [] #empty list to store marks
    for i in range(3): #range 3 because i want marks of 3 subjects
        mark = float(input("Enter Marks of Subject:"))
        #to add marks in list we use append()
        marks.append(mark)
        #using roll number as a key so we can access data of
        #any student by using roll number
    students[roll] = {
        "name": name,
        "age": age,
        "marks": marks
    }
    print("Student Added Successfully!")
def update_marks():
    roll = input("Enter Roll Number: ")
    #check if entered roll no. is in dictionary
    if roll in students:
        marks = [] #created new marks list
        for i in range(3): #add new marks of 3 subjects
            mark = float(input("Enter New Marks of Subject: "))
            marks.append(mark)
        students[roll]["marks"] = marks
        print("Marks Updated Successfully!")
    else:
        print("Student Not Found")

def search_student(): #search function to check student exist or not
    roll = input("Enter Roll Number: ")
    if roll in students:
        print("Name :", students[roll]["name"])
        print("Age :", students[roll]["age"])
        print("Marks :", students[roll]["marks"])
    else:
        print("Student Not Found!")

def display_students():
    #check dictionary is empty or not
    if len(students) == 0:
        print("No Records Found!")
    else:
        for roll, data in students.items(): #to print the data of student one by one
            print("Roll No :", roll)
            print("Name :", data["name"])
            print("Age :", data["age"])
            print("Marks :", data["marks"])

def delete_student():
    roll = input("Enter Roll Number: ")

    if roll in students:
        students.pop(roll)
        print("Student Deleted Successfully!")
    else:
        print("Student Not Found!")

while True:
    print("Student Management System")
    print("1. Add Student")
    print("2. Update Marks")
    print("3. Search Student")
    print("4. Display All Students")
    print("5. Delete Student")
    print("6. Exit")
    choice = input("Enter Your Choice: ")
    if choice == "1":
        add_student()
    elif choice == "2":
        update_marks()
    elif choice == "3":
        search_student()
    elif choice == "4":
        display_students()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Program Ended.")
        break
    else:
        print("Invalid Choice!")