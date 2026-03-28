# Error Handling in Python

# Basic try-except
print("--- Division Example ---")
try:
    a = 10
    b = 0
    result = a / b
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

# Multiple except blocks
print("\n--- Multiple Exceptions ---")
try:
    num = int("hello")
except ValueError:
    print("Error: Invalid integer input!")
except TypeError:
    print("Error: Type error occurred!")

# Handling any exception
print("\n--- Generic Exception ---")
try:
    numbers = [1, 2, 3]
    print(numbers[5])
except Exception as e:
    print(f"Error occurred: {e}")

# Using else block
print("\n--- Try-Except-Else ---")
try:
    num = int(input("Enter a number (default 5): ") or "5")
    result = 20 / num
except ValueError:
    print("Invalid input!")
except ZeroDivisionError:
    print("Cannot divide by zero!")
else:
    print(f"Result: {result}")

# Using finally block
print("\n--- Try-Except-Finally ---")
try:
    file = open("test.txt", "r")
    content = file.read()
except FileNotFoundError:
    print("File not found!")
finally:
    print("This always executes, whether exception occurred or not.")

# Custom exception
class CustomError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

# Raising custom exception
print("\n--- Custom Exception ---")
try:
    age = int(input("Enter your age (default 20): ") or "20")
    if age < 0:
        raise CustomError("Age cannot be negative!")
    print(f"Age is valid: {age}")
except CustomError as e:
    print(f"Custom Error: {e.message}")
except ValueError:
    print("Age must be a number!")

# Exception handling with validation
def safe_divide(a, b):
    try:
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            raise TypeError("Both arguments must be numbers")
        if b == 0:
            raise ValueError("Divisor cannot be zero")
        return a / b
    except (TypeError, ValueError) as e:
        return f"Error: {e}"

print("\n--- Function with Error Handling ---")
print(f"10 / 2 = {safe_divide(10, 2)}")
print(safe_divide(10, 0))
print(safe_divide("10", 2))
