# File Handling in Python

# Writing to a file
print("Writing to a file...")
file = open("sample.txt", "w")
file.write("Hello, World!\n")
file.write("This is a Python learning repository.\n")
file.write("Let's learn file handling.\n")
file.close()
print("File created successfully!")

# Reading from a file
print("\nReading from the file...")
file = open("sample.txt", "r")
content = file.read()
print(content)
file.close()

# Reading line by line
print("\nReading line by line...")
file = open("sample.txt", "r")
for line in file:
    print(line.strip())
file.close()

# Appending to a file
print("\nAppending to the file...")
file = open("sample.txt", "a")
file.write("Added a new line.\n")
file.close()

# Reading all lines
print("\nAll lines in the file:")
file = open("sample.txt", "r")
lines = file.readlines()
for i, line in enumerate(lines):
    print(f"{i+1}: {line.strip()}")
file.close()

# Using context manager (recommended way)
print("\nUsing context manager...")
with open("sample.txt", "r") as file:
    content = file.read()
    print("File content using 'with' statement:")
    print(content)
# File is automatically closed

# Checking if file exists
import os
print("\nFile operations:")
if os.path.exists("sample.txt"):
    print("sample.txt exists")
    print(f"File size: {os.path.getsize('sample.txt')} bytes")
else:
    print("File does not exist")

# Renaming file
# os.rename("sample.txt", "renamed.txt")
# print("File renamed")

# Deleting file (commented out to preserve the file)
# os.remove("sample.txt")
# print("File deleted")
