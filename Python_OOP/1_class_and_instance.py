# Python Object-Oriented Programming

class Employee:
    pass

emp1 = Employee()
emp2 = Employee()

print(emp1)
print(emp2)

emp1.first = 'John'
emp1.last = 'Smith'
emp1.email = 'john.smith@company.com'
emp1.pay = 500

emp2.first = 'Jane'
emp2.last = 'Doe'
emp2.email = 'jane.doe@company.com'
emp2.pay = 900

print(emp1.email)
print(emp2.email)


print('******* Using class ******')

class Employee:

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = f'{first}.{last}@company.com'

    def fullname(self):
        return f'{self.first} {self.last}'

emp1 = Employee('John', 'Smith', 500)
emp2 = Employee('Jane', 'Doe', 900)

print(emp1.email)
print(emp2.email)

print(f'{emp1.first} {emp1.last}')
print(f'{emp2.first} {emp2.last}')

print('******* Using method ******')

print(emp1.fullname())
print(emp2.fullname())

print(Employee.fullname(emp1))
