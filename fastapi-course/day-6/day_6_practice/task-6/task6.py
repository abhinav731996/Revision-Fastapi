# Q6. Mini Project Extension
# Employee JSON project ko extend karo:
# - Employee add karne ka function.
# - All employees view karne ka function.
# - Employee ID se search karne ka function.
# - Salary ₹40,000 se zyada wale employees filter karne ka function.
# - Updated data JSON file mein save karna.

import json

def load_employees():
    try:
        with open("employee.json", "r", encoding="utf-8") as file:
            employees = json.load(file)
            return employees
    except FileNotFoundError:
        print("Employee file not found !!")
        return []
    except json.JSONDecodeError:
        print("Invalid JSON file !!")
        return []

def save_employees(employees):
    with open("employee.json", "w", encoding="utf-8") as file:
        json.dump(employees, file)


def add_employee(employee):
    employees = load_employees()
    employees.append(employee)
    save_employees(employees)
    print("Employee added successfully !!")

def view_all_employees():
    employees = load_employees()
    if not employees:
        print("No employee records found !!")
        return
    print("\nAll Employee Records :-")
    for emp in employees:
        print(f"ID: {emp['id']}, Name: {emp['name']}, Department: {emp['department']}, Salary: {emp['salary']}")
        print("-----------------------------------")

def search_employee_by_id(employee_id):
    employees = load_employees()
    for emp in employees:
        if emp['id'] == employee_id:
            print(f"Employee Found: ID: {emp['id']}, Name: {emp['name']}, Department: {emp['department']}, Salary: {emp['salary']}")
            return
    print("Employee not found !!")

def filter_employees_by_salary(min_salary):
    employees = load_employees()
    filtered_employees = [emp for emp in employees if emp['salary'] > min_salary]
    if not filtered_employees:
        print(f"No employees found with salary greater than ₹{min_salary} !!")
        return
    print(f"\nEmployees with Salary greater than ₹{min_salary} :-")
    for emp in filtered_employees:
        print(f"ID: {emp['id']}, Name: {emp['name']}, Department: {emp['department']}, Salary: {emp['salary']}")
        print("-----------------------------------")

def main():
    while True:
        print("\nEmployee Management System")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee by ID")
        print("4. Filter Employees by Salary > ₹40,000")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            employee_id = int(input("Enter Employee ID: "))
            name = input("Enter Employee Name: ")
            department = input("Enter Employee Department: ")
            salary = float(input("Enter Employee Salary: "))
            employee = {
                "id": employee_id,
                "name": name,
                "department": department,
                "salary": salary
            }
            add_employee(employee)

        elif choice == '2':
            view_all_employees()

        elif choice == '3':
            employee_id = int(input("Enter Employee ID to search: "))
            search_employee_by_id(employee_id)

        elif choice == '4':
            filter_employees_by_salary(40000)

        elif choice == '5':
            print("Exiting the program.")
            break

        else:
            print("Invalid choice !! Please try again.")

if __name__ == "__main__":
    main()

