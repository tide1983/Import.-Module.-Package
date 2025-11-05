from application.salary import calculate_salary
from application.db.people import get_employees
from datetime import datetime

print("Программа запущена!")

current_date = datetime.now().date()
print(f"Текущая дата: {current_date}")

calculate_salary()
get_employees()