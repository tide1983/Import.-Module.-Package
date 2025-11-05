from application.salary import *
from application.db.people import *
from datetime import datetime

def main():
    current_date = datetime.now().date()
    print(f"Текущая дата: {current_date}")
    print("-" * 40)
    
    calculate_salary()
    get_employees()

if __name__ == '__main__':
    main()