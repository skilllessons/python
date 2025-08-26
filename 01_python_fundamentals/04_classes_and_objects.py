"""
Python Fundamentals: Classes and Objects
=======================================

This module covers Object-Oriented Programming in Python, including
classes, objects, inheritance, polymorphism, and advanced OOP concepts.
"""

from typing import Any, List, Dict, Optional, Union
from abc import ABC, abstractmethod
import time

# ============================================================================
# 1. BASIC CLASS DEFINITION
# ============================================================================

def demonstrate_basic_classes():
    """Show basic class definition and usage."""
    
    class Person:
        """A simple class representing a person."""
        
        def __init__(self, name: str, age: int):
            """Initialize a Person object."""
            self.name = name
            self.age = age
        
        def greet(self) -> str:
            """Return a greeting message."""
            return f"Hello, my name is {self.name} and I am {self.age} years old."
        
        def have_birthday(self) -> None:
            """Increment the person's age by 1."""
            self.age += 1
            print(f"Happy birthday! {self.name} is now {self.age} years old.")
    
    # Create instances
    person1 = Person("Alice", 25)
    person2 = Person("Bob", 30)
    
    print("Basic Classes:")
    print("-" * 20)
    print(person1.greet())
    print(person2.greet())
    person1.have_birthday()

# ============================================================================
# 2. CLASS ATTRIBUTES AND METHODS
# ============================================================================

def demonstrate_class_attributes():
    """Show class attributes and different types of methods."""
    
    class BankAccount:
        """A class representing a bank account."""
        
        # Class attribute (shared by all instances)
        interest_rate = 0.05
        account_counter = 0
        
        def __init__(self, owner: str, initial_balance: float = 0.0):
            """Initialize a bank account."""
            self.owner = owner
            self.balance = initial_balance
            self.account_number = BankAccount.account_counter
            BankAccount.account_counter += 1
        
        def deposit(self, amount: float) -> None:
            """Deposit money into the account."""
            if amount > 0:
                self.balance += amount
                print(f"Deposited ${amount:.2f}. New balance: ${self.balance:.2f}")
            else:
                print("Invalid deposit amount.")
        
        def withdraw(self, amount: float) -> bool:
            """Withdraw money from the account."""
            if amount > 0 and amount <= self.balance:
                self.balance -= amount
                print(f"Withdrew ${amount:.2f}. New balance: ${self.balance:.2f}")
                return True
            else:
                print("Invalid withdrawal amount or insufficient funds.")
                return False
        
        def add_interest(self) -> None:
            """Add interest to the account."""
            interest = self.balance * self.interest_rate
            self.balance += interest
            print(f"Added ${interest:.2f} interest. New balance: ${self.balance:.2f}")
        
        @classmethod
        def change_interest_rate(cls, new_rate: float) -> None:
            """Change the interest rate for all accounts."""
            cls.interest_rate = new_rate
            print(f"Interest rate changed to {new_rate:.1%}")
        
        @staticmethod
        def validate_amount(amount: float) -> bool:
            """Validate if an amount is positive."""
            return amount > 0
        
        def __str__(self) -> str:
            """String representation of the account."""
            return f"Account {self.account_number}: {self.owner} - ${self.balance:.2f}"
    
    # Create accounts
    account1 = BankAccount("Alice", 1000.0)
    account2 = BankAccount("Bob", 500.0)
    
    print("\nClass Attributes and Methods:")
    print("-" * 30)
    print(account1)
    print(account2)
    
    account1.deposit(200.0)
    account1.withdraw(100.0)
    account1.add_interest()
    
    # Change interest rate for all accounts
    BankAccount.change_interest_rate(0.06)
    account2.add_interest()
    
    # Test static method
    print(f"Is 100 valid? {BankAccount.validate_amount(100)}")
    print(f"Is -50 valid? {BankAccount.validate_amount(-50)}")

# ============================================================================
# 3. INHERITANCE
# ============================================================================

def demonstrate_inheritance():
    """Show inheritance and method overriding."""
    
    class Animal:
        """Base class for animals."""
        
        def __init__(self, name: str, species: str):
            self.name = name
            self.species = species
        
        def make_sound(self) -> str:
            """Make a generic animal sound."""
            return "Some animal sound"
        
        def get_info(self) -> str:
            """Get information about the animal."""
            return f"{self.name} is a {self.species}"
    
    class Dog(Animal):
        """A class representing a dog."""
        
        def __init__(self, name: str, breed: str):
            super().__init__(name, "Dog")
            self.breed = breed
        
        def make_sound(self) -> str:
            """Override the make_sound method."""
            return "Woof! Woof!"
        
        def fetch(self) -> str:
            """Dog-specific method."""
            return f"{self.name} is fetching the ball!"
    
    class Cat(Animal):
        """A class representing a cat."""
        
        def __init__(self, name: str, color: str):
            super().__init__(name, "Cat")
            self.color = color
        
        def make_sound(self) -> str:
            """Override the make_sound method."""
            return "Meow! Meow!"
        
        def climb(self) -> str:
            """Cat-specific method."""
            return f"{self.name} is climbing the tree!"
    
    # Create animals
    dog = Dog("Buddy", "Golden Retriever")
    cat = Cat("Whiskers", "Orange")
    
    print("\nInheritance:")
    print("-" * 15)
    print(dog.get_info())
    print(dog.make_sound())
    print(dog.fetch())
    
    print(cat.get_info())
    print(cat.make_sound())
    print(cat.climb())

# ============================================================================
# 4. POLYMORPHISM
# ============================================================================

def demonstrate_polymorphism():
    """Show polymorphism in action."""
    
    class Shape(ABC):
        """Abstract base class for shapes."""
        
        @abstractmethod
        def area(self) -> float:
            """Calculate the area of the shape."""
            pass
        
        @abstractmethod
        def perimeter(self) -> float:
            """Calculate the perimeter of the shape."""
            pass
    
    class Rectangle(Shape):
        """A class representing a rectangle."""
        
        def __init__(self, width: float, height: float):
            self.width = width
            self.height = height
        
        def area(self) -> float:
            return self.width * self.height
        
        def perimeter(self) -> float:
            return 2 * (self.width + self.height)
    
    class Circle(Shape):
        """A class representing a circle."""
        
        def __init__(self, radius: float):
            self.radius = radius
        
        def area(self) -> float:
            import math
            return math.pi * self.radius ** 2
        
        def perimeter(self) -> float:
            import math
            return 2 * math.pi * self.radius
    
    class Triangle(Shape):
        """A class representing a triangle."""
        
        def __init__(self, a: float, b: float, c: float):
            self.a = a
            self.b = b
            self.c = c
        
        def area(self) -> float:
            # Heron's formula
            s = (self.a + self.b + self.c) / 2
            return (s * (s - self.a) * (s - self.b) * (s - self.c)) ** 0.5
        
        def perimeter(self) -> float:
            return self.a + self.b + self.c
    
    # Create shapes
    shapes = [
        Rectangle(5, 3),
        Circle(4),
        Triangle(3, 4, 5)
    ]
    
    print("\nPolymorphism:")
    print("-" * 15)
    
    for shape in shapes:
        print(f"{shape.__class__.__name__}:")
        print(f"  Area: {shape.area():.2f}")
        print(f"  Perimeter: {shape.perimeter():.2f}")

# ============================================================================
# 5. ENCAPSULATION
# ============================================================================

def demonstrate_encapsulation():
    """Show encapsulation using private attributes and properties."""
    
    class BankAccount:
        """A bank account with encapsulated attributes."""
        
        def __init__(self, owner: str, initial_balance: float = 0.0):
            self._owner = owner  # Protected attribute
            self.__balance = initial_balance  # Private attribute
            self.__transactions = []  # Private attribute
        
        @property
        def owner(self) -> str:
            """Get the account owner (read-only)."""
            return self._owner
        
        @property
        def balance(self) -> float:
            """Get the account balance (read-only)."""
            return self.__balance
        
        @property
        def transactions(self) -> List[str]:
            """Get transaction history (read-only)."""
            return self.__transactions.copy()
        
        def deposit(self, amount: float) -> None:
            """Deposit money into the account."""
            if amount > 0:
                self.__balance += amount
                self.__transactions.append(f"Deposit: +${amount:.2f}")
                print(f"Deposited ${amount:.2f}")
            else:
                print("Invalid deposit amount.")
        
        def withdraw(self, amount: float) -> bool:
            """Withdraw money from the account."""
            if amount > 0 and amount <= self.__balance:
                self.__balance -= amount
                self.__transactions.append(f"Withdrawal: -${amount:.2f}")
                print(f"Withdrew ${amount:.2f}")
                return True
            else:
                print("Invalid withdrawal amount or insufficient funds.")
                return False
        
        def get_balance(self) -> float:
            """Get the current balance."""
            return self.__balance
    
    # Create account
    account = BankAccount("Alice", 1000.0)
    
    print("\nEncapsulation:")
    print("-" * 15)
    print(f"Owner: {account.owner}")
    print(f"Balance: ${account.balance:.2f}")
    
    account.deposit(200.0)
    account.withdraw(100.0)
    
    print(f"Final balance: ${account.balance:.2f}")
    print(f"Transactions: {account.transactions}")

# ============================================================================
# 6. SPECIAL METHODS (MAGIC METHODS)
# ============================================================================

def demonstrate_special_methods():
    """Show special methods (magic methods) in Python."""
    
    class Vector:
        """A simple 2D vector class."""
        
        def __init__(self, x: float, y: float):
            self.x = x
            self.y = y
        
        def __str__(self) -> str:
            """String representation."""
            return f"Vector({self.x}, {self.y})"
        
        def __repr__(self) -> str:
            """Detailed string representation."""
            return f"Vector(x={self.x}, y={self.y})"
        
        def __add__(self, other: 'Vector') -> 'Vector':
            """Add two vectors."""
            return Vector(self.x + other.x, self.y + other.y)
        
        def __sub__(self, other: 'Vector') -> 'Vector':
            """Subtract two vectors."""
            return Vector(self.x - other.x, self.y - other.y)
        
        def __mul__(self, scalar: float) -> 'Vector':
            """Multiply vector by scalar."""
            return Vector(self.x * scalar, self.y * scalar)
        
        def __eq__(self, other: 'Vector') -> bool:
            """Check if two vectors are equal."""
            return self.x == other.x and self.y == other.y
        
        def __len__(self) -> int:
            """Return the magnitude of the vector."""
            import math
            return int(math.sqrt(self.x**2 + self.y**2))
        
        def magnitude(self) -> float:
            """Calculate the magnitude of the vector."""
            import math
            return math.sqrt(self.x**2 + self.y**2)
    
    # Create vectors
    v1 = Vector(3, 4)
    v2 = Vector(1, 2)
    
    print("\nSpecial Methods:")
    print("-" * 20)
    print(f"v1: {v1}")
    print(f"v2: {v2}")
    print(f"v1 + v2: {v1 + v2}")
    print(f"v1 - v2: {v1 - v2}")
    print(f"v1 * 2: {v1 * 2}")
    print(f"v1 == v2: {v1 == v2}")
    print(f"Length of v1: {len(v1)}")
    print(f"Magnitude of v1: {v1.magnitude():.2f}")

# ============================================================================
# 7. EXERCISES
# ============================================================================

def exercises():
    """Practice exercises for classes and objects."""
    
    print("\n" + "="*50)
    print("CLASSES AND OBJECTS EXERCISES")
    print("="*50)
    
    # Exercise 1: Create a Student class
    print("\nExercise 1: Student Class")
    # Create a Student class with name, grades, and methods to add grades and calculate GPA
    # Your code here:
    # class Student:
    #     ...
    
    # Exercise 2: Create a Library system
    print("\nExercise 2: Library System")
    # Create Book and Library classes with methods to add/remove books and search
    # Your code here:
    # class Book:
    #     ...
    # class Library:
    #     ...
    
    # Exercise 3: Create a Calculator class
    print("\nExercise 3: Calculator Class")
    # Create a Calculator class with methods for basic operations and history
    # Your code here:
    # class Calculator:
    #     ...

# ============================================================================
# 8. MINI PROJECT: Simple Game System
# ============================================================================

class Character:
    """Base class for game characters."""
    
    def __init__(self, name: str, health: int, attack: int):
        self.name = name
        self.health = health
        self.max_health = health
        self.attack = attack
    
    def is_alive(self) -> bool:
        """Check if character is alive."""
        return self.health > 0
    
    def take_damage(self, damage: int) -> None:
        """Take damage from an attack."""
        self.health = max(0, self.health - damage)
        print(f"{self.name} took {damage} damage. Health: {self.health}")
    
    def heal(self, amount: int) -> None:
        """Heal the character."""
        self.health = min(self.max_health, self.health + amount)
        print(f"{self.name} healed {amount} HP. Health: {self.health}")

class Warrior(Character):
    """A warrior character with special abilities."""
    
    def __init__(self, name: str):
        super().__init__(name, health=100, attack=15)
    
    def heavy_strike(self, target: Character) -> None:
        """Perform a heavy strike attack."""
        damage = self.attack * 2
        target.take_damage(damage)
        print(f"{self.name} performs a heavy strike!")

class Mage(Character):
    """A mage character with magic abilities."""
    
    def __init__(self, name: str):
        super().__init__(name, health=60, attack=20)
        self.mana = 100
    
    def fireball(self, target: Character) -> None:
        """Cast a fireball spell."""
        if self.mana >= 30:
            damage = self.attack + 10
            target.take_damage(damage)
            self.mana -= 30
            print(f"{self.name} casts fireball!")
        else:
            print(f"{self.name} doesn't have enough mana!")

def test_game_system():
    """Test the simple game system."""
    print("\n" + "="*50)
    print("MINI PROJECT: Simple Game System")
    print("="*50)
    
    # Create characters
    warrior = Warrior("Aragorn")
    mage = Mage("Gandalf")
    
    print(f"Warrior: {warrior.name} - Health: {warrior.health}, Attack: {warrior.attack}")
    print(f"Mage: {mage.name} - Health: {mage.health}, Attack: {mage.attack}, Mana: {mage.mana}")
    
    # Simulate a battle
    print("\nBattle begins!")
    warrior.heavy_strike(mage)
    mage.fireball(warrior)
    warrior.heavy_strike(mage)
    mage.fireball(warrior)
    
    print(f"\nFinal status:")
    print(f"{warrior.name}: Health {warrior.health}")
    print(f"{mage.name}: Health {mage.health}, Mana {mage.mana}")

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("Python Fundamentals: Classes and Objects")
    print("="*50)
    
    # Run demonstrations
    demonstrate_basic_classes()
    demonstrate_class_attributes()
    demonstrate_inheritance()
    demonstrate_polymorphism()
    demonstrate_encapsulation()
    demonstrate_special_methods()
    
    # Run exercises
    exercises()
    
    # Run mini project
    test_game_system()
    
    print("\n" + "="*50)
    print("Classes and objects module completed! Practice the exercises above.")
    print("="*50)
