"""Calculate employee salary increment."""

salary = 150000
print(f"Salary: {salary:.2f}")
increment_percentage = 50

updated_salary = (salary + (salary * increment_percentage / 100)) * 12
print(f"Salary with increment: {updated_salary:.2f}")
