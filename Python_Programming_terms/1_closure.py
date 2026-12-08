# Closures
# A closure is a inner function that has remembers and has access to
# variables in the local scope in which it was created,
# even after the outer function has finished executing.

#Example 1

def outer_func():
    message = "Hello, World!"

    def inner_func():
        print(message)

    return inner_func

my_func = outer_func()
my_func()

#Example 2
def outer_func(msg):
    message = msg

    def inner_func():
        print(message)

    return inner_func

hi_func = outer_func("Hi")
hello_func = outer_func("Hello")

hi_func()
hello_func()

# Example 3

import logging
logging.basicConfig(filename='log.txt', level=logging.INFO)

def logger(func):
    def log_func(*args):
        logging.info(f'Running {func.__name__} with arguments {args}')
        print(func(*args))
    return log_func

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

add_logger = logger(add)
subtract_logger = logger(subtract)

add_logger(5, 3)
subtract_logger(10, 4)
