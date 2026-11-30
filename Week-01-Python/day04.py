
# stock = [15, 0, 25, 8, 0, 12, 5]
# print(stock[2])
# new_stock = []
# for i in range(len(stock)):
#     if stock[i] == 0:
#         print("Item", i, "is out of stock")
#         stock.pop(i)
#     else:
#         new_stock.append(stock[i])
# print("Items in stock:", new_stock)
stock = [15, 0, 25, 8, 0, 12, 5]

new_stock = []

for i in range(len(stock)):
    if stock[i] == 0:
        print("Item", i+1, "is out of stock")
    else:
        new_stock.append(stock[i])

print("Items in stock:", new_stock)

# ---------------------------------------------------------

# Object Oriented Programming


# Encapsulation

class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance


account = BankAccount(5000)

account.deposit(2000)

print("Balance:", account.get_balance())


# --------------------------------------------------------


# inheritance

class Animal:

    def eat(self):
        print("Animals can eat")


class Dog(Animal):

    def bark(self):
        print("Dog can bark")


d = Dog()

d.eat()
d.bark()

# --------------------------------------------------------

# polymorphism

class Dog:

    def sound(self):
        print("Dog barks")


class Cat:

    def sound(self):
        print("Cat meows")


class Cow:

    def sound(self):
        print("Cow moos")


animals = [Dog(), Cat(), Cow()]

for animal in animals:
    animal.sound()


# --------------------------------------------------------

# abstraction


from abc import ABC, abstractmethod


class ATM(ABC):

    @abstractmethod
    def withdraw(self):
        pass


class SBI(ATM):

    def withdraw(self):
        print("Amount withdrawn from SBI ATM")


atm = SBI()

atm.withdraw()