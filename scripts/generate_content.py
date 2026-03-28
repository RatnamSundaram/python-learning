#!/usr/bin/env python3
"""
Python Learning Repository - Automated Content Generator
Generates new learning content based on rotating weekly schedule.
"""

import os
import subprocess
from datetime import datetime
from pathlib import Path

# Define the rotating weekly schedule
SCHEDULE = {
    1: ["Mon", "Wed", "Fri", "Sun"],      # Week 1 pattern
    2: ["Tue", "Wed", "Fri", "Sun"],      # Week 2 pattern
    3: ["Mon", "Tue", "Wed", "Thu"],      # Week 3 pattern
}

# Content templates for different modules
EXERCISES_TEMPLATES = {
    "01_basics": [
        """# Basic Python Exercises

## Exercise 1: Variable Assignment
# Create variables for person's name, age, and city
# Print them in a formatted string

name = "John"
age = 25
city = "Mumbai"
print(f"{name} is {age} years old and lives in {city}")

## Exercise 2: Type Conversion
# Convert a string number to integer and perform calculation

num_str = "100"
num_int = int(num_str)
result = num_int * 2
print(f"Double of {num_str} is {result}")

## Exercise 3: String Operations
# Practice string methods

text = "python programming"
print(f"Uppercase: {text.upper()}")
print(f"Capitalized: {text.capitalize()}")
print(f"Length: {len(text)}")

## Exercise 4: Boolean Logic
# Practice boolean operations

is_raining = True
is_cold = False
should_stay_inside = is_raining or is_cold
print(f"Should stay inside? {should_stay_inside}")

## Exercise 5: Simple Math
# Calculate area and perimeter of a rectangle

length = 10
width = 5
area = length * width
perimeter = 2 * (length + width)
print(f"Area: {area}, Perimeter: {perimeter}")
"""
    ],
    "02_control_flow": [
        """# Control Flow Exercises

## Exercise 1: Grade Calculator
# Input marks and output grade

marks = 78
if marks >= 80:
    grade = 'A'
elif marks >= 70:
    grade = 'B'
elif marks >= 60:
    grade = 'C'
else:
    grade = 'D'
print(f"Marks: {marks}, Grade: {grade}")

## Exercise 2: Number Classification
# Check if number is positive, negative, or zero

number = -5
if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")

## Exercise 3: Sum of Numbers
# Use loop to sum numbers from 1 to 10

total = 0
for i in range(1, 11):
    total += i
print(f"Sum of 1 to 10: {total}")

## Exercise 4: Print Pattern
# Print a simple pattern using loops

for i in range(1, 6):
    print("*" * i)

## Exercise 5: Even Numbers Filter
# Print even numbers from 1 to 20

even_numbers = []
for num in range(1, 21):
    if num % 2 == 0:
        even_numbers.append(num)
print(f"Even numbers: {even_numbers}")
"""
    ],
    "03_functions": [
        """# Function Exercises

## Exercise 1: Simple Calculator Function
# Create a function that performs basic operations

def calculate(a, b, operation):
    if operation == 'add':
        return a + b
    elif operation == 'subtract':
        return a - b
    elif operation == 'multiply':
        return a * b
    elif operation == 'divide':
        return a / b if b != 0 else 'Error'

print(calculate(10, 5, 'add'))
print(calculate(10, 5, 'multiply'))

## Exercise 2: String Length Checker
# Create a function to check string length

def check_length(text):
    if len(text) < 5:
        return "Short"
    elif len(text) < 10:
        return "Medium"
    else:
        return "Long"

print(check_length("hi"))
print(check_length("hello"))
print(check_length("hello world"))

## Exercise 3: List Sum Function
# Create a function to sum list elements

def sum_list(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

print(sum_list([1, 2, 3, 4, 5]))

## Exercise 4: Palindrome Checker
# Check if a string is palindrome

def is_palindrome(text):
    clean = text.lower().replace(" ", "")
    return clean == clean[::-1]

print(is_palindrome("racecar"))
print(is_palindrome("hello"))

## Exercise 5: Factorial Function
# Calculate factorial of a number

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(f"Factorial of 5: {factorial(5)}")
"""
    ],
    "04_data_structures": [
        """# Data Structures Exercises

## Exercise 1: List Manipulation
# Practice list operations

numbers = [1, 2, 3, 4, 5]
numbers.append(6)
numbers.insert(0, 0)
numbers.remove(3)
print(f"Modified list: {numbers}")
print(f"Length: {len(numbers)}")

## Exercise 2: Dictionary Operations
# Create and manipulate a dictionary

student = {
    "name": "Alice",
    "age": 20,
    "grade": "A"
}
student['email'] = "alice@example.com"
student['age'] = 21
print(student)
print(f"Name: {student.get('name')}")

## Exercise 3: Tuple Unpacking
# Practice tuple operations

person = ("Bob", 25, "Engineer")
name, age, job = person
print(f"{name} is a {age} year old {job}")

## Exercise 4: Set Operations
# Work with sets

set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
print(f"Union: {set1 | set2}")
print(f"Intersection: {set1 & set2}")
print(f"Difference: {set1 - set2}")

## Exercise 5: Dictionary from List
# Create dictionary from list data

names = ["Alice", "Bob", "Charlie"]
ages = [20, 22, 21]
students = dict(zip(names, ages))
print(students)
"""
    ]
}

FEATURES_TEMPLATES = {
    "05_file_handling": "# New file handling feature",
    "06_oop": "# New OOP example",
    "07_error_handling": "# New error handling pattern",
    "08_projects": "# New project enhancement"
}

def get_week_schedule():
    """Get the schedule for current week."""
    now = datetime.now()
    week_num = now.isocalendar()[1]  # ISO week number
    schedule_week = ((week_num - 1) % 3) + 1  # Convert to 1-3
    return SCHEDULE[schedule_week]

def get_day_name(date=None):
    """Get day name for given date."""
    if date is None:
        date = datetime.now()
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    return days[date.weekday()]

def should_run_today():
    """Check if today is a scheduled day."""
    today = get_day_name()
    schedule = get_week_schedule()
    return today in schedule

def generate_content():
    """Generate new learning content."""
    if not should_run_today():
        print(f"Today ({get_day_name()}) is not a scheduled day. Skipping update.")
        return False

    now = datetime.now()
    week_num = now.isocalendar()[1]

    # Choose module to update
    modules = list(EXERCISES_TEMPLATES.keys())
    module_index = (week_num - 1) % len(modules)
    module = modules[module_index]

    # Create filename
    filename = f"{module}/learning_exercises_{now.strftime('%Y%m%d')}.py"

    # Get template
    if module in EXERCISES_TEMPLATES:
        template = EXERCISES_TEMPLATES[module][0]
    else:
        template = f"# New learning content - {now.strftime('%Y-%m-%d')}\n"

    # Write file
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, 'w') as f:
        f.write(template)

    # Commit and push
    try:
        subprocess.run(['git', 'add', filename], check=True)

        commit_message = f"Add learning exercises for {module} - {now.strftime('%B %d, %Y')}"
        subprocess.run(['git', 'commit', '-m', commit_message], check=True)

        print(f"✓ Created and committed: {filename}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error during git operations: {e}")
        return False

if __name__ == "__main__":
    print(f"Running at: {datetime.now()}")
    print(f"Today: {get_day_name()}")
    print(f"This week's schedule: {get_week_schedule()}")

    if generate_content():
        print("\n✓ Content generation successful!")
    else:
        print("\n✗ Content generation skipped or failed.")
