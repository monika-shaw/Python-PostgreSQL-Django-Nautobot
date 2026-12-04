from employee import Employee
from manager import EmployeeManager

manager = EmployeeManager()

while True:

    print("\n1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Delete Employee")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        emp = Employee(
            input("Employee ID: "),
            input("Name: "),
            float(input("Salary: "))
        )
        manager.add_employee(emp)

    elif choice == "2":
        manager.view_employees()

    elif choice == "3":
        emp = manager.search_employee(input("Employee ID: "))

        if emp:
            print(emp.__dict__)
        else:
            print("Employee not found!")

    elif choice == "4":
        manager.delete_employee(input("Employee ID: "))

    elif choice == "5":
        break

    else:
        print("Invalid choice!")