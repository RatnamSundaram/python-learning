# Loops in Python

# For loop with range
print("Numbers 1 to 5:")
for i in range(1, 6):
    print(i)

print("\nEven numbers from 0 to 10:")
for i in range(0, 11, 2):
    print(i)

# For loop with list
fruits = ["apple", "banana", "cherry", "mango"]
print("\nFruits:")
for fruit in fruits:
    print(fruit)

# For loop with enumerate
print("\nFruits with index:")
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# While loop
print("\nCounting down from 5:")
count = 5
while count > 0:
    print(count)
    count -= 1

# While loop with break
print("\nSearch for 3:")
num = 1
while True:
    print(num)
    if num == 3:
        print("Found it!")
        break
    num += 1

# Continue statement
print("\nSkip even numbers:")
for i in range(1, 6):
    if i % 2 == 0:
        continue
    print(i)

# Nested loops
print("\nMultiplication table (3x3):")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i}*{j}={i*j}", end="  ")
    print()

# Else with loop
print("\nLoop completed successfully:")
for i in range(3):
    print(i)
else:
    print("Loop finished without break")
