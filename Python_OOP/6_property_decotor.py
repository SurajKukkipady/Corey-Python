class Employee:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    @property
    def fullname(self):
        return '{} {}'.format(self.first, self.last)

    @property
    def email(self):
        return '{} {}@email.com'.format(self.first, self.last)

    @fullname.setter
    def fullname(self, value):
        first, last = value.split(' ')
        self.first = first
        self.last = last

    @fullname.deleter
    def fullname(self):
        print('Deleting first and last name')
        del self.first
        del self.last

emp1 = Employee('John', 'Smith')

emp1.first = 'Jim'

print(emp1.first)
print(emp1.fullname)
print(emp1.email)

emp1.fullname = 'Bob Smith'
print(emp1.fullname)
print(emp1.email)

del emp1.fullname

#print(emp1.first)
