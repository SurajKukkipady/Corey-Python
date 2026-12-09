# First-class functions

def square(x):
    return x*x

f = square

print(f(5))
print(square)

# Higher order function

def my_map(func, arg_list):
    result = []
    for i in arg_list:
        result.append(func(i))
    return result

square = my_map(square, [1,2,3,4,5])
print(square)

# Closure

def logger(msg):
    def log_message():
        print('Log:', msg)
    return log_message

log_hi = logger('Hi!')
log_hi()