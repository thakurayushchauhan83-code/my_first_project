students = {}

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        roll = input("Enter Roll Number: ")
        name = input("Enter Student Name: ")
        students[roll] = name
        print("Student Added Successfully!")

    elif choice == "2":
        for roll, name in students.items():
            print(roll, name)

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")
