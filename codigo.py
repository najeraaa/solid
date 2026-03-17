class EmployeeManager:
    def __init__(self):
        self.employees = []

    def add_employee(self, name, salary, email):
        employee = {
            "name": name,
            "salary": salary,
            "email": email
        }
        self.employees.append(employee)

    def calculate_payroll(self):
        total = 0
        for employee in self.employees:
            total += employee["salary"]
        return total

    def save_to_file(self):
        print("Saving employees to file...")

    def send_email_report(self):
        print("Sending payroll report by email...")

    def generate_pdf_report(self):
        print("Generating PDF report...")

    def print_employee_details(self):
        for employee in self.employees:
            print("Name:", employee["name"])
            print("Salary:", employee["salary"])
            print("Email:", employee["email"])
