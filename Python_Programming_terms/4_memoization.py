import time

# Without memoization
def expensive_func(num):
    print(f"Calculating square of {num}")
    time.sleep(1)  # Simulate some delay
    return num * num

result = expensive_func(5)
print(result)

result = expensive_func(5)
print(result)

result = expensive_func(10)
print(result)

result = expensive_func(10)
print(result)

# With memoization
memo = {}

def expensive_func(num):
    if num in memo:
        print(f"Retrieving square of {num} from cache")
        return memo[num]
    print(f"Calculating square of {num}")
    time.sleep(1)  # Simulate some delay
    result = num * num
    memo[num] = result
    return result

result = expensive_func(5)
print(result)

result = expensive_func(5)
print(result)

result = expensive_func(10)
print(result)

result = expensive_func(10)
print(result)