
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

class Developer(Employee):
    raise_amount = 1.10

    def __init__(self, first, last, pay, prog_lang):
        #Employee.__init__(self, first, last, pay)
        super().__init__(first, last, pay)
        self.prog_lang = prog_lang

class Manager(Employee):
    def __init__(self, first, last, pay, employees=None):
        super().__init__(first, last, pay)
        if employees is None:
            self.employees = []
        else:
            self.employees = employees

    def add_emp(self, emp):
        if emp not in self.employees:
            self.employees.append(emp)

    def remove_emp(self, emp):
        if emp in self.employees:
            self.employees.remove(emp)

    def print_emps(self):
        for emp in self.employees:
            print('-->', emp.fullname())


dev_1 = Developer('Dev', 'Smith', 500, 'Python')
dev_2 = Developer('Jane', 'Doe', 900, 'JavaScript')

mgr_1 = Manager('John', 'Manager', 1500, [dev_1, dev_2])

#print(help(Developer))

print(dev_1.fullname())
print(dev_2.fullname())

print(dev_1.prog_lang)
print(dev_2.prog_lang)

print(mgr_1.email)
mgr_1.print_emps()

mgr_1.remove_emp(dev_1)
mgr_1.print_emps()