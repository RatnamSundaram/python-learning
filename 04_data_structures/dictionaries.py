# Dictionaries in Python

# Creating a dictionary
student = {
    "name": "Ratnam",
    "age": 25,
    "city": "Chennai",
    "marks": 85
}

print("Student dictionary:", student)

# Accessing values
print(f"\nName: {student['name']}")
print(f"Age: {student['age']}")
print(f"Marks: {student.get('marks')}")

# Adding new key-value pairs
student['email'] = "ratnam@example.com"
student['phone'] = "9876543210"
print(f"\nAfter adding: {student}")

# Modifying values
student['age'] = 26
student['marks'] = 88
print(f"After modification: {student}")

# Removing items
del student['phone']
print(f"After deletion: {student}")

removed_value = student.pop('email')
print(f"After pop: {student}, removed: {removed_value}")

# Dictionary methods
print(f"\nKeys: {student.keys()}")
print(f"Values: {student.values()}")
print(f"Items: {student.items()}")

# Checking if key exists
print(f"\nIs 'name' in student? {'name' in student}")
print(f"Is 'phone' in student? {'phone' in student}")

# Iterating through dictionary
print("\nIterating through dictionary:")
for key, value in student.items():
    print(f"{key}: {value}")

# Dictionary with complex values
company = {
    "name": "TechCorp",
    "employees": 500,
    "departments": ["IT", "HR", "Sales"],
    "location": {
        "city": "Bangalore",
        "country": "India"
    }
}

print(f"\nCompany name: {company['name']}")
print(f"First department: {company['departments'][0]}")
print(f"City: {company['location']['city']}")

# Dictionary comprehension
squares_dict = {x: x**2 for x in range(1, 6)}
print(f"\nSquares dictionary: {squares_dict}")

# Merging dictionaries (Python 3.9+)
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged = {**dict1, **dict2}
print(f"Merged: {merged}")
