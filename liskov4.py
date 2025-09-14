class Employee:
    def calculate_salary(self):
        pass

class FullTimeEmployee(Employee):
    def calculate_salary(self):
        return 50000

class Intern(Employee):
    def calculate_salary(self):
        return 10000

def show_salary(emp: Employee):
    print(emp.calculate_salary())

show_salary(FullTimeEmployee())
show_salary(Intern())

