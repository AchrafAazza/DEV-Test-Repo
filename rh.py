"""
Human Resources (RH) Management System
Created by: Student 1 (You)

Manages employees and HR data
"""


class Employee:
    def __init__(self, emp_id, name, position, salary):
        self.emp_id = emp_id
        self.name = name
        self.position = position
        self.salary = salary
        self.status = "Active"

    def __str__(self):
        return f"ID: {self.emp_id} | {self.name} - {self.position} (${self.salary}/year)"


class HRSystem:
    def __init__(self, company_name):
        self.company_name = company_name
        self.employees = {}
        self.payroll = []

    def hire_employee(self, emp_id, name, position, salary):
        """Hire a new employee"""
        if emp_id in self.employees:
            print(f"❌ Employee ID {emp_id} already exists")
            return False

        employee = Employee(emp_id, name, position, salary)
        self.employees[emp_id] = employee
        print(f"✅ Employee {name} hired as {position}")
        return True

    def remove_employee(self, emp_id):
        """Remove employee"""
        if emp_id not in self.employees:
            print(f"❌ Employee ID {emp_id} not found")
            return False

        name = self.employees[emp_id].name
        del self.employees[emp_id]
        print(f"✅ Employee {name} removed from system")
        return True

    def get_employee(self, emp_id):
        """Get employee information"""
        if emp_id not in self.employees:
            print(f"❌ Employee ID {emp_id} not found")
            return None
        return self.employees[emp_id]

    def list_employees(self):
        """List all employees"""
        if not self.employees:
            print("No employees in system")
            return

        print(f"\n👥 {self.company_name} - Employee List:")
        for emp_id, employee in self.employees.items():
            print(f"  {employee}")

    def calculate_payroll(self):
        """Calculate total payroll"""
        total = sum(emp.salary for emp in self.employees.values())
        return total

    def show_summary(self):
        """Display HR summary"""
        print(f"\n🏢 {self.company_name} - HR Summary")
        print(f"👨‍💼 Total Employees: {len(self.employees)}")
        print(f"💼 Total Payroll: ${self.calculate_payroll():,.2f}/year")
        self.list_employees()


if __name__ == "__main__":
    # Example usage
    hr = HRSystem("TechCorp")
    hr.hire_employee(1, "Alice", "Manager", 60000)
    hr.hire_employee(2, "Bob", "Developer", 50000)
    hr.hire_employee(3, "Charlie", "Designer", 45000)
    hr.show_summary()
