class EmployeeManager:

    def __init__(self):
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)
        print("Employee added!")

    def view_employees(self):
        for emp in self.employees:
            print(emp.emp_id, emp.name, emp.salary)

    def search_employee(self, emp_id):
        for emp in self.employees:
            if emp.emp_id == emp_id:
                return emp
        return None

    def delete_employee(self, emp_id):
        emp = self.search_employee(emp_id)

        if emp:
            self.employees.remove(emp)
            print("Employee deleted!")
        else:
            print("Employee not found!")