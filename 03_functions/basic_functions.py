# Functions in Python

# Simple function with no parameters
def greet():
    print("Hello, World!")

greet()

# Function with parameters
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Ratnam")
greet_person("Anjali")

# Function with return value
def add(a, b):
    return a + b

result = add(5, 3)
print(f"5 + 3 = {result}")

# Function with multiple parameters and return
def calculate(x, y, operation):
    if operation == "add":
        return x + y
    elif operation == "subtract":
        return x - y
    elif operation == "multiply":
        return x * y
    elif operation == "divide":
        return x / y if y != 0 else "Cannot divide by zero"

print(f"10 + 5 = {calculate(10, 5, 'add')}")
print(f"10 - 5 = {calculate(10, 5, 'subtract')}")
print(f"10 * 5 = {calculate(10, 5, 'multiply')}")
print(f"10 / 5 = {calculate(10, 5, 'divide')}")

# Function with default parameters
def introduce(name, age=18, city="Unknown"):
    print(f"My name is {name}, I am {age} years old and from {city}")

introduce("Alice")
introduce("Bob", 25)
introduce("Charlie", 30, "Mumbai")

# Function with multiple return values
def divide_and_remainder(a, b):
    quotient = a // b
    remainder = a % b
    return quotient, remainder

q, r = divide_and_remainder(17, 5)
print(f"17 divided by 5: quotient={q}, remainder={r}")

# Variable number of arguments (*args)
def sum_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total

print(f"Sum of 1,2,3,4,5 = {sum_numbers(1, 2, 3, 4, 5)}")
print(f"Sum of 10,20 = {sum_numbers(10, 20)}")
