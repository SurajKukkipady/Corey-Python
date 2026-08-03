
class Employee:

    num_of_emp = 0
    raise_amount = 1.04

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = f'{first}.{last}@company.com'

        Employee.num_of_emp += 1

    def fullname(self):
        return f'{self.first} {self.last}'

    def apply_raise(self):
        self.pay = int(self.pay * self.raise_amount)

    @classmethod
    def set_raise_amount(cls, amount):
        cls.raise_amount = amount

    @classmethod
    def from_string(cls, emp_str):
        first, last, pay = emp_str.split('-')
        return cls(first, last, pay)

    @staticmethod
    def is_workday(day):
        return not day.weekday() == 5 or day.weekday() == 6

emp1 = Employee('John', 'Smith', 500)
emp2 = Employee('Jane', 'Doe', 900)

Employee.set_raise_amount(1.05)

print(Employee.raise_amount)
print(emp1.raise_amount)
print(emp2.raise_amount)

emp_str_1 = 'John-Smith-500'
new_emp_1 = Employee.from_string(emp_str_1)

print(new_emp_1.fullname())
print(new_emp_1.email)

import datetime
my_date = datetime.date.today()

print(Employee.is_workday(my_date))