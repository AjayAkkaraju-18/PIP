# Dictionary – Find the Student with Highest Marks
students = {
    "Ajay": 85,
    "Rahul": 92,
    "Priya": 78,
    "Arun": 95
}

highest = 0
topper = ""

for name, marks in students.items():
    if marks > highest:
        highest = marks
        topper = name

print("Topper:", topper)
print("Highest Marks:", highest)

# ---------------------------------------------------------

# List – Find the Largest Number

numbers = [10, 25, 5, 40, 15]

largest = numbers[0]

for i in numbers:
    if i > largest:
        largest = i

print("Largest number:", largest)


# ---------------------------------------------------------

# List – Remove Duplicates
numbers = [10, 20, 10, 30, 20, 40]

result = []

for i in numbers:
    if i not in result:
        result.append(i)

print(result)

# ---------------------------------------------------------
# Tuple – Find Sum of Elements
numbers = (10, 20, 30, 40, 50)

total = 0

for i in numbers:
    total += i

print("Sum:", total)



# ---------------------------------------------------------


# String – Find Frequency of Each Character


word = "programming"

frequency = {}

for i in word:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] = 1

print(frequency)

# ---------------------------------------------------------


# Packages and Modules in python


# Math Module – Square Root and Power
import math

num = 25

print("Square root:", math.sqrt(num))
print("Power:", math.pow(num, 2))
print("Factorial:", math.factorial(5))

#------------- 

#  Random Module – Generate Random Numbers

import random

numbers = []

for i in range(5):
    num = random.randint(1, 100)
    numbers.append(num)

print("Random numbers:", numbers)

# ------
# Datetime Module – Calculate Age


from datetime import date

birth_year = 2003

current_year = date.today().year

age = current_year - birth_year

print("Your age:", age)