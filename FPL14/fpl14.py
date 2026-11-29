class Employee:
    def __init__(self, name, basic_salary):
        self.name = name
        self.basic_salary = basic_salary

    def calculate_salary(self):
        return self.basic_salary


class Faculty(Employee):
    def calculate_salary(self):
        return self.basic_salary * 1.20


class Staff(Employee):
    def calculate_salary(self):
        return self.basic_salary * 1.10


def display_payroll(employee_type, name, salary):
    if employee_type == "Faculty":
        employee = Faculty(name, salary)
    else:
        employee = Staff(name, salary)
    print(f"Name: {employee.name}")
    print(f"Type: {employee_type}")
    print(f"Net Salary: {employee.calculate_salary():.2f}")
