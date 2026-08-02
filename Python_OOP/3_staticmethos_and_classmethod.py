# Instance variable are
# Class variable are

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
        pass

emp1 = Employee('John', 'Smith', 500)
emp2 = Employee('Jane', 'Doe', 900)

print(emp1.pay)
emp1.apply_raise()
print(emp1.pay)

print(Employee.num_of_emp)