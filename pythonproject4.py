class Employee:
    # Class variable (shared by all objects)
    company_name = "TechCorp"

    def __init__(self, employee_name):
        # Instance variable (unique to each object)
        self.employee_name = employee_name

    def display(self):
        print(f"Employee Name: {self.employee_name}, Company: {Employee.company_name}")


# Example usage
emp1 = Employee("Alice")
emp2 = Employee("Bob")

emp1.display()
emp2.display()
