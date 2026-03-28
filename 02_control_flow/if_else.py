# If-Else Statements

# Basic if statement
age = 18

if age >= 18:
    print("You are an adult")

# If-else statement
marks = 45

if marks >= 50:
    print("You passed")
else:
    print("You failed")

# If-elif-else statement
score = 75

if score >= 80:
    print("Grade: A")
elif score >= 70:
    print("Grade: B")
elif score >= 60:
    print("Grade: C")
elif score >= 50:
    print("Grade: D")
else:
    print("Grade: F")

# Nested if statements
age = 25
has_license = True

if age >= 18:
    if has_license:
        print("You can drive")
    else:
        print("You need a license to drive")
else:
    print("You are too young to drive")

# Ternary operator
number = 10
result = "Even" if number % 2 == 0 else "Odd"
print(f"{number} is {result}")

# Multiple conditions
temperature = 35
humidity = 60

if temperature > 30 and humidity > 50:
    print("It's hot and humid")
elif temperature > 30 or humidity > 50:
    print("It's either hot or humid")
else:
    print("Weather is pleasant")
