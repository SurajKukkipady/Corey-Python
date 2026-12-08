# In python a string is immutable

a = "Hello"
print(a)
print(f'Memory address of a: {id(a)}')

a = "World"
print(a)
print(f'Memory address of a: {id(a)}')

# In python a list is mutable

b = [1, 2, 3]
print(b)
print(f'Memory address of b: {id(b)}')

b.append(4)
print(b)
print(f'Memory address of b: {id(b)}')