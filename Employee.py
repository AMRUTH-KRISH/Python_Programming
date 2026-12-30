class Employee:
	def __init__(self, emp_id, emp_name, salary):
		self.emp_id = emp_id
		self.emp_name = emp_name
		self.salary = salary
	
	def calculate_salary(self):
		da = (10/100)*self.salary
		hra = (20/100)*self.salary
		gross_salary = self.salary+da+hra
		print(f"Gross Salary: {gross_salary}")

	def display(self):
		print("Employee Details")
		print(f"ID: {self.emp_id}")
		print(f"Name: {self.emp_name}")
		print(f"Basic Salary: {self.salary}")

id = int(input("Enter Employee ID: "))
name = input("Enter Employee Name: ")
salary = int(input("Enter Basic Salary: "))

emp1 = Employee(id, name, salary)
emp1.display()
emp1.calculate_salary()