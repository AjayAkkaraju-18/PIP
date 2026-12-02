# Check even or odd number

def check(num):
    if num % 2 == 0:
        print("Even number")
    else:
        print("Odd number")

check(15)

# Find Factorial of a Number


def factorial(num):
    fact = 1

    for i in range(1, num + 1):
        fact = fact * i

    return fact

print("Factorial:", factorial(5))


# Check Palindrome

def palindrome(word):
    reverse = ""

    for i in word:
        reverse = i + reverse

    if word == reverse:
        print("Palindrome")
    else:
        print("Not Palindrome")

palindrome("madam")


# count of vowels in a string

def count_vowels(word):
    count = 0

    for i in word:
        if i in "aeiou":
            count += 1

    return count

print("Vowels:", count_vowels("education"))

# fibanoci series

def fibonacci(n):
    a = 0
    b = 1

    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b

fibonacci(7)


# --------------------------------------------------


# OOps concepts

# Encapsulation – Student Marks

class Student:

    def __init__(self, marks):
        self.__marks = marks

    def update_marks(self, new_marks):
        self.__marks = new_marks

    def display(self):
        print("Student Marks:", self.__marks)


s = Student(75)

s.display()

s.update_marks(90)

s.display()

# ----------------------------------------

# Inheritance – Employee and Manager


class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)


class Manager(Employee):

    def department(self):
        print("Department: IT")


m = Manager("Ajay", 40000)

m.display()
m.department()