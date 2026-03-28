# Lists in Python

# Creating lists
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]

print("Fruits list:", fruits)
print("Numbers list:", numbers)
print("Mixed list:", mixed)

# Accessing list elements
print(f"\nFirst fruit: {fruits[0]}")
print(f"Last fruit: {fruits[-1]}")
print(f"Second number: {numbers[1]}")

# Slicing lists
print(f"\nFirst 2 fruits: {fruits[0:2]}")
print(f"Last 2 numbers: {numbers[-2:]}")
print(f"Every other number: {numbers[::2]}")

# Modifying lists
fruits[1] = "mango"
print(f"\nAfter modification: {fruits}")

# Adding elements to list
fruits.append("orange")
print(f"After append: {fruits}")

fruits.insert(1, "grape")
print(f"After insert: {fruits}")

# Removing elements from list
fruits.remove("cherry")
print(f"After remove: {fruits}")

last_fruit = fruits.pop()
print(f"After pop: {fruits}, removed: {last_fruit}")

# List methods
numbers = [5, 2, 8, 1, 9]
print(f"\nOriginal: {numbers}")

numbers.sort()
print(f"After sort: {numbers}")

numbers.reverse()
print(f"After reverse: {numbers}")

# List length and searching
print(f"\nLength of numbers: {len(numbers)}")
print(f"Is 5 in numbers? {5 in numbers}")
print(f"Index of 8: {numbers.index(8)}")

# Combining lists
list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = list1 + list2
print(f"\nCombined lists: {combined}")

# List comprehension
squares = [x**2 for x in range(1, 6)]
print(f"Squares of 1-5: {squares}")

even_numbers = [x for x in range(1, 11) if x % 2 == 0]
print(f"Even numbers 1-10: {even_numbers}")
