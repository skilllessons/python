"""
Python Fundamentals: Control Flow - PRACTICE VERSION
===================================================

This is a blank version for you to practice coding.
Fill in the functions and complete the exercises!
"""

from typing import List, Dict, Any, Optional, Tuple
import time

# ============================================================================
# 1. CONDITIONAL STATEMENTS - PRACTICE
# ============================================================================

def demonstrate_conditionals():
    """Demonstrate various conditional constructs in Python."""
    
    # TODO: Write functions that demonstrate:
    # - Basic if-elif-else statements
    # - Conditional expressions (ternary operator)
    # - Using 'in' operator
    # - Multiple conditions with logical operators
    pass

# ============================================================================
# 2. LOOPS - PRACTICE
# ============================================================================

def demonstrate_loops():
    """Demonstrate different types of loops in Python."""
    
    # TODO: Write code that demonstrates:
    # - For loops with range
    # - For loops with enumerate
    # - For loops with dictionaries
    # - While loops
    # - Loop control statements (break, continue)
    pass

# ============================================================================
# 3. LIST COMPREHENSIONS - PRACTICE
# ============================================================================

def demonstrate_comprehensions():
    """Show the power and efficiency of list comprehensions."""
    
    # TODO: Write code that demonstrates:
    # - Basic list comprehensions
    # - List comprehensions with conditions
    # - Nested list comprehensions
    # - Dictionary comprehensions
    # - Set comprehensions
    # - Generator expressions
    pass

# ============================================================================
# 4. ADVANCED CONTROL FLOW - PRACTICE
# ============================================================================

def demonstrate_advanced_control_flow():
    """Show advanced control flow patterns."""
    
    # TODO: Write code that demonstrates:
    # - Command parsing with pattern matching logic
    # - Exception handling in loops
    # - Context managers
    # - Error handling patterns
    pass

# ============================================================================
# 5. PERFORMANCE CONSIDERATIONS - PRACTICE
# ============================================================================

def performance_examples():
    """Show performance differences between different approaches."""
    
    # TODO: Write code that compares:
    # - Inefficient vs efficient filtering
    # - List comprehensions vs traditional loops
    # - Generators vs lists for memory usage
    # - Time and memory measurements
    pass

# ============================================================================
# 6. EXERCISES - COMPLETE THESE!
# ============================================================================

def exercises():
    """Practice exercises for control flow."""
    
    print("\n" + "="*50)
    print("EXERCISES - COMPLETE THESE!")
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
    print("\nExercise 4: Command Parser")
    # Write a function to parse different types of commands
    # (add, subtract, multiply, divide)
    # Your code here:
    # def parse_command(command: str) -> Optional[float]:
    #     ...

# ============================================================================
# 7. MINI PROJECT: Simple Game Loop - BUILD THIS!
# ============================================================================

class NumberGuessingGame:
    """A simple number guessing game demonstrating control flow."""
    
    def __init__(self, min_num: int = 1, max_num: int = 100):
        # TODO: Initialize the game with min/max numbers and attempts
        pass
    
    def play(self) -> bool:
        """Play one complete game."""
        # TODO: Implement the game loop:
        # - Generate random target number
        # - Loop for user input
        # - Provide feedback (too high/low)
        # - Track attempts
        # - Return True if won, False if lost
        pass
    
    def get_stats(self) -> Dict[str, Any]:
        """Get game statistics."""
        # TODO: Return game statistics
        pass

def test_game():
    """Test the NumberGuessingGame class."""
    print("\n" + "="*50)
    print("MINI PROJECT: Number Guessing Game")
    print("="*50)
    
    # TODO: Create a game instance and test it
    # game = NumberGuessingGame(1, 50)
    # result = game.play()
    # print(f"Game result: {result}")

# ============================================================================
# ADDITIONAL CHALLENGES - TRY THESE!
# ============================================================================

def additional_challenges():
    """Additional coding challenges for practice."""
    
    print("\n" + "="*50)
    print("ADDITIONAL CHALLENGES")
    print("="*50)
    
    # Challenge 1: Word frequency counter
    print("\nChallenge 1: Word Frequency Counter")
    # Write a function that counts word frequencies in a text
    # Your code here:
    # def count_words(text: str) -> Dict[str, int]:
    #     ...
    
    # Challenge 2: Matrix operations
    print("\nChallenge 2: Matrix Operations")
    # Write functions to transpose and multiply matrices
    # Your code here:
    # def transpose_matrix(matrix: List[List[int]]) -> List[List[int]]:
    #     ...
    
    # Challenge 3: Recursive functions
    print("\nChallenge 3: Recursive Functions")
    # Write recursive functions for factorial and fibonacci
    # Your code here:
    # def factorial(n: int) -> int:
    #     ...
    # def fibonacci(n: int) -> int:
    #     ...

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("Python Fundamentals: Control Flow - PRACTICE VERSION")
    print("="*60)
    
    # TODO: Uncomment and complete these functions
    # demonstrate_conditionals()
    # demonstrate_loops()
    # demonstrate_comprehensions()
    # demonstrate_advanced_control_flow()
    # performance_examples()
    
    # Run exercises
    exercises()
    
    # Run mini project
    test_game()
    
    # Run additional challenges
    additional_challenges()
    
    print("\n" + "="*50)
    print("Practice module ready! Fill in the code above.")
    print("="*50)
