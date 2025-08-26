"""
Python Fundamentals: Control Flow
=================================

This module covers Python's control flow constructs including conditionals,
loops, comprehensions, and best practices for writing efficient code.
"""

from typing import List, Dict, Any, Optional, Tuple
import time
import sys

# ============================================================================
# 1. CONDITIONAL STATEMENTS
# ============================================================================

def demonstrate_conditionals():
    """Demonstrate various conditional constructs in Python."""
    
    # Basic if-elif-else
    def grade_student(score: int) -> str:
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"
    
    # Conditional expressions (ternary operator)
    def is_adult(age: int) -> str:
        return "adult" if age >= 18 else "minor"
    
    # Using 'in' operator
    def check_vowel(char: str) -> bool:
        vowels = "aeiouAEIOU"
        return char in vowels
    
    # Multiple conditions
    def validate_password(password: str) -> Tuple[bool, str]:
        if len(password) < 8:
            return False, "Password too short"
        elif not any(c.isupper() for c in password):
            return False, "Need uppercase letter"
        elif not any(c.islower() for c in password):
            return False, "Need lowercase letter"
        elif not any(c.isdigit() for c in password):
            return False, "Need digit"
        else:
            return True, "Valid password"
    
    # Test the functions
    print(f"Grade for 85: {grade_student(85)}")
    print(f"Age 20 is: {is_adult(20)}")
    print(f"'a' is vowel: {check_vowel('a')}")
    print(f"'x' is vowel: {check_vowel('x')}")
    
    is_valid, message = validate_password("weak")
    print(f"Password 'weak': {message}")
    
    is_valid, message = validate_password("StrongPass123")
    print(f"Password 'StrongPass123': {message}")

# ============================================================================
# 2. LOOPS
# ============================================================================

def demonstrate_loops():
    """Demonstrate different types of loops in Python."""
    
    # For loop with range
    print("Counting from 1 to 5:")
    for i in range(1, 6):
        print(f"  {i}")
    
    # For loop with enumerate
    fruits = ["apple", "banana", "cherry"]
    print("\nFruits with index:")
    for index, fruit in enumerate(fruits):
        print(f"  {index}: {fruit}")
    
    # For loop with dictionary
    person = {"name": "John", "age": 30, "city": "New York"}
    print("\nPerson details:")
    for key, value in person.items():
        print(f"  {key}: {value}")
    
    # While loop
    print("\nCountdown:")
    count = 5
    while count > 0:
        print(f"  {count}")
        count -= 1
    
    # Loop control statements
    print("\nLoop with break and continue:")
    for i in range(10):
        if i == 3:
            continue  # Skip 3
        if i == 7:
            break     # Stop at 7
        print(f"  {i}")

# ============================================================================
# 3. LIST COMPREHENSIONS
# ============================================================================

def demonstrate_comprehensions():
    """Show the power and efficiency of list comprehensions."""
    
    # Basic list comprehension
    squares = [x**2 for x in range(10)]
    print(f"Squares: {squares}")
    
    # List comprehension with condition
    even_squares = [x**2 for x in range(10) if x % 2 == 0]
    print(f"Even squares: {even_squares}")
    
    # Nested list comprehension
    matrix = [[i + j for j in range(3)] for i in range(3)]
    print(f"3x3 matrix: {matrix}")
    
    # Dictionary comprehension
    word_lengths = {word: len(word) for word in ["hello", "world", "python"]}
    print(f"Word lengths: {word_lengths}")
    
    # Set comprehension
    unique_chars = {char for char in "hello world" if char.isalpha()}
    print(f"Unique letters: {unique_chars}")
    
    # Generator expression (memory efficient)
    large_squares = (x**2 for x in range(1000000))
    print(f"Generator object: {large_squares}")
    # Only computes values when needed

# ============================================================================
# 4. ADVANCED CONTROL FLOW
# ============================================================================

def demonstrate_advanced_control_flow():
    """Show advanced control flow patterns."""
    
    # Command parsing with pattern matching logic
    def analyze_command(command: str) -> str:
        parts = command.split()
        if parts == ["quit"]:
            return "Exiting..."
        elif parts == ["help"]:
            return "Available commands: quit, help, status"
        elif parts and parts[0] == "status":
            return f"Status with args: {parts[1:]}"
        else:
            return f"Unknown command: {command}"
    
    # Exception handling in loops
    def safe_divide_list(numbers: List[Tuple[int, int]]) -> List[Optional[float]]:
        results = []
        for a, b in numbers:
            try:
                result = a / b
                results.append(result)
            except ZeroDivisionError:
                results.append(None)
            except Exception as e:
                print(f"Unexpected error: {e}")
                results.append(None)
        return results
    
    # Context managers
    def demonstrate_context_manager():
        # Simulating file operations
        print("Opening file...")
        try:
            # Simulate file operations
            print("Processing file...")
            time.sleep(0.1)  # Simulate work
        finally:
            print("Closing file...")
    
    # Test the functions
    print(f"Command 'quit': {analyze_command('quit')}")
    print(f"Command 'status check': {analyze_command('status check')}")
    print(f"Command 'unknown': {analyze_command('unknown')}")
    
    divisions = [(10, 2), (5, 0), (8, 4)]
    results = safe_divide_list(divisions)
    print(f"Safe divisions: {results}")
    
    demonstrate_context_manager()

# ============================================================================
# 5. PERFORMANCE CONSIDERATIONS
# ============================================================================

def performance_examples():
    """Show performance differences between different approaches."""
    
    # Inefficient way
    def inefficient_filter(numbers: List[int]) -> List[int]:
        result = []
        for num in numbers:
            if num % 2 == 0:
                result.append(num)
        return result
    
    # Efficient way with list comprehension
    def efficient_filter(numbers: List[int]) -> List[int]:
        return [num for num in numbers if num % 2 == 0]
    
    # Even more efficient with generator
    def generator_filter(numbers: List[int]):
        return (num for num in numbers if num % 2 == 0)
    
    # Test performance
    large_list = list(range(100000))
    
    start_time = time.time()
    result1 = inefficient_filter(large_list)
    time1 = time.time() - start_time
    
    start_time = time.time()
    result2 = efficient_filter(large_list)
    time2 = time.time() - start_time
    
    start_time = time.time()
    result3 = list(generator_filter(large_list))
    time3 = time.time() - start_time
    
    print(f"Inefficient time: {time1:.4f} seconds")
    print(f"List comprehension time: {time2:.4f} seconds")
    print(f"Generator time: {time3:.4f} seconds")
    
    # Memory usage comparison
    import sys
    print(f"Memory for list comprehension: {sys.getsizeof(result2)} bytes")
    print(f"Memory for generator: {sys.getsizeof(generator_filter(large_list))} bytes")

# ============================================================================
# 6. EXERCISES
# ============================================================================

def exercises():
    """Practice exercises for control flow."""
    
    print("\n" + "="*50)
    print("EXERCISES")
    print("="*50)
    
    # Exercise 1: FizzBuzz
    print("\nExercise 1: FizzBuzz")
    # Write a function that prints numbers from 1 to 100
    # For multiples of 3, print "Fizz"
    # For multiples of 5, print "Buzz"
    # For multiples of both, print "FizzBuzz"
    # Your code here:
    # def fizzbuzz():
    #     ...
    
    # Exercise 2: Prime numbers
    print("\nExercise 2: Prime Numbers")
    # Write a function that returns all prime numbers up to n
    # Your code here:
    # def get_primes(n: int) -> List[int]:
    #     ...
    
    # Exercise 3: List comprehension challenge
    print("\nExercise 3: Advanced List Comprehension")
    # Create a list comprehension that generates all possible
    # combinations of two lists [1,2,3] and ['a','b','c']
    # Your code here:
    # combinations = ...
    
    # Exercise 4: Pattern matching
    print("\nExercise 4: Pattern Matching")
    # Write a function using match statement to parse different
    # types of commands (add, subtract, multiply, divide)
    # Your code here:
    # def parse_command(command: str) -> Optional[float]:
    #     ...

# ============================================================================
# 7. MINI PROJECT: Simple Game Loop
# ============================================================================

class NumberGuessingGame:
    """A simple number guessing game demonstrating control flow."""
    
    def __init__(self, min_num: int = 1, max_num: int = 100):
        self.min_num = min_num
        self.max_num = max_num
        self.attempts = 0
        self.max_attempts = 10
    
    def play(self) -> bool:
        """Play one complete game."""
        import random
        target = random.randint(self.min_num, self.max_num)
        
        print(f"\nI'm thinking of a number between {self.min_num} and {self.max_num}")
        print(f"You have {self.max_attempts} attempts")
        
        while self.attempts < self.max_attempts:
            try:
                guess = int(input(f"Enter your guess (attempt {self.attempts + 1}): "))
                self.attempts += 1
                
                if guess < target:
                    print("Too low!")
                elif guess > target:
                    print("Too high!")
                else:
                    print(f"Congratulations! You guessed it in {self.attempts} attempts!")
                    return True
                
                remaining = self.max_attempts - self.attempts
                if remaining > 0:
                    print(f"Attempts remaining: {remaining}")
                
            except ValueError:
                print("Please enter a valid number!")
                continue
        
        print(f"Game over! The number was {target}")
        return False
    
    def get_stats(self) -> Dict[str, Any]:
        """Get game statistics."""
        return {
            "attempts": self.attempts,
            "max_attempts": self.max_attempts,
            "success_rate": self.attempts / self.max_attempts if self.attempts > 0 else 0
        }

def test_game():
    """Test the NumberGuessingGame class."""
    print("\n" + "="*50)
    print("MINI PROJECT: Number Guessing Game")
    print("="*50)
    
    game = NumberGuessingGame(1, 50)
    # Uncomment the next line to play the game
    # game.play()
    
    # For demonstration, we'll just show the structure
    print("Game structure created. Uncomment game.play() to play!")

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("Python Fundamentals: Control Flow")
    print("="*50)
    
    # Run demonstrations
    demonstrate_conditionals()
    print("\n" + "-"*30)
    
    demonstrate_loops()
    print("\n" + "-"*30)
    
    demonstrate_comprehensions()
    print("\n" + "-"*30)
    
    demonstrate_advanced_control_flow()
    print("\n" + "-"*30)
    
    performance_examples()
    
    # Run exercises
    exercises()
    
    # Run mini project
    test_game()
    
    print("\n" + "="*50)
    print("Module completed! Practice the exercises above.")
    print("="*50)
