# Tuples and Sets in Python

# Tuples - immutable sequences
print("--- TUPLES ---")
colors = ("red", "green", "blue")
print(f"Colors: {colors}")

# Accessing tuple elements
print(f"First color: {colors[0]}")
print(f"Last color: {colors[-1]}")

# Tuple slicing
print(f"First two colors: {colors[0:2]}")

# Tuple unpacking
color1, color2, color3 = colors
print(f"Unpacked: {color1}, {color2}, {color3}")

# Tuples are immutable
# colors[0] = "yellow"  # This would cause an error

# Converting tuple to list
colors_list = list(colors)
colors_list[0] = "yellow"
colors = tuple(colors_list)
print(f"After modification: {colors}")

# Creating a single element tuple
single = (42,)  # Note the comma
print(f"Single element tuple: {single}, type: {type(single)}")

# Tuple methods
numbers = (1, 2, 2, 3, 3, 3)
print(f"\nTuple: {numbers}")
print(f"Count of 3: {numbers.count(3)}")
print(f"Index of 2: {numbers.index(2)}")

# Sets - unordered collection of unique elements
print("\n--- SETS ---")
unique_numbers = {1, 2, 3, 4, 5}
print(f"Set: {unique_numbers}")

# Adding to set
unique_numbers.add(6)
print(f"After add: {unique_numbers}")

# Removing from set
unique_numbers.remove(3)
print(f"After remove: {unique_numbers}")

# Set with duplicate values (duplicates are removed)
numbers_set = {1, 1, 2, 2, 3, 3}
print(f"\nSet with duplicates: {numbers_set}")

# Set operations
set1 = {1, 2, 3}
set2 = {2, 3, 4, 5}

print(f"\nSet1: {set1}")
print(f"Set2: {set2}")

# Union
print(f"Union: {set1 | set2}")

# Intersection
print(f"Intersection: {set1 & set2}")

# Difference
print(f"Difference (set1 - set2): {set1 - set2}")

# Symmetric difference
print(f"Symmetric difference: {set1 ^ set2}")

# Checking membership
print(f"\nIs 2 in set1? {2 in set1}")
print(f"Is 5 in set1? {5 in set1}")

# Converting list to set
list_nums = [1, 2, 2, 3, 3, 4]
unique_nums = set(list_nums)
print(f"\nList: {list_nums}")
print(f"Unique: {unique_nums}")
