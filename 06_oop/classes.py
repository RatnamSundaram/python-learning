# Object-Oriented Programming in Python

# Basic class definition
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print(f"{self.year} {self.brand} {self.model}")

    def age(self, current_year):
        return current_year - self.year

# Creating objects
car1 = Car("Toyota", "Corolla", 2020)
car2 = Car("Honda", "Civic", 2022)

car1.display_info()
car2.display_info()

print(f"Car1 age: {car1.age(2026)} years")
print(f"Car2 age: {car2.age(2026)} years")

# Class with methods
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print(f"Name: {self.name}, Roll: {self.roll_no}, Marks: {self.marks}")

    def grade(self):
        if self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        else:
            return "D"

    def pass_or_fail(self):
        return "Pass" if self.marks >= 50 else "Fail"

# Creating student objects
s1 = Student("Alice", 101, 85)
s2 = Student("Bob", 102, 65)
s3 = Student("Charlie", 103, 40)

print("\nStudent Information:")
s1.display()
print(f"Grade: {s1.grade()}, Status: {s1.pass_or_fail()}")

s2.display()
print(f"Grade: {s2.grade()}, Status: {s2.pass_or_fail()}")

s3.display()
print(f"Grade: {s3.grade()}, Status: {s3.pass_or_fail()}")

# Class variables vs instance variables
class Circle:
    pi = 3.14159  # Class variable

    def __init__(self, radius):
        self.radius = radius  # Instance variable

    def area(self):
        return self.pi * self.radius ** 2

    def circumference(self):
        return 2 * self.pi * self.radius

c1 = Circle(5)
c2 = Circle(10)

print(f"\nCircle 1 - Radius: {c1.radius}, Area: {c1.area():.2f}, Circumference: {c1.circumference():.2f}")
print(f"Circle 2 - Radius: {c2.radius}, Area: {c2.area():.2f}, Circumference: {c2.circumference():.2f}")

# Constructor and destructor concepts
class Person:
    count = 0  # Class variable to count objects

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Person.count += 1

    def __str__(self):
        return f"{self.name} is {self.age} years old"

    @staticmethod
    def total_people():
        return f"Total people: {Person.count}"

p1 = Person("Ratnam", 25)
p2 = Person("Anjali", 23)
p3 = Person("Vikram", 28)

print(f"\n{p1}")
print(f"{p2}")
print(f"{p3}")
print(Person.total_people())
