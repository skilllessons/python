"""
Python Fundamentals: Variables and Types - PRACTICE VERSION
==========================================================

This is a blank version for you to practice coding.
Fill in the functions and complete the exercises!
"""

from typing import Any, List, Dict, Tuple, Optional, Union
import sys

# ============================================================================
# 1. VARIABLES AND ASSIGNMENT - PRACTICE
# ============================================================================

def demonstrate_variables():
    """Demonstrate variable assignment and naming conventions."""
    # TODO: Write code to demonstrate:
     a = 1 # - Variable assignment
     a , b, c, d = 1, 2, 3, 4 # - Multiple assignment
     a, b = b, a # - Variable unpacking
     a_variable = "a_variable" # - Naming conventions 
     a_variable_2 = "a_variable_2" # - Naming conventions 
     a_variable_3 = "a_variable_3" # - Naming conventions 
     a_variable_4 = "a_variable_4" # - Naming conventions 
     a_variable_5 = "a_variable_5" # - Naming conventions 
     a_variable_6 = "a_variable_6" # - Naming conventions 
     a_variable_7 = "a_variable_7" # - Naming conventions 
    pass

# ============================================================================
# 2. BASIC DATA TYPES - PRACTICE
# ============================================================================

def explore_basic_types():
    """Explore Python's basic data types and their characteristics."""
    # TODO: Create variables of different types and print their types:
    # - Integer, float, complex numbers
    # - Boolean values
    # - Strings (simple, multi-line, f-strings)
    # - None type
    pass

# ============================================================================
# 3. TYPE HINTS - PRACTICE
# ============================================================================

def demonstrate_type_hints():
    """Show how to use type hints for better code documentation."""
    
    # TODO: Write functions with proper type hints:
    # - Function that takes a string and returns a string
    # - Function that takes two floats and returns a float
    # - Function that takes a list of integers and returns a list of integers
    # - Function that returns Optional[Dict]
    # - Function that accepts Union types
    pass

# ============================================================================
# 4. TYPE CHECKING AND VALIDATION - PRACTICE
# ============================================================================

def type_validation_examples():
    """Show how to validate types and handle type-related issues."""
    
    # TODO: Write functions that:
    # - Safely divide two numbers with type checking
    # - Validate and convert age to integer
    # - Handle different input types gracefully
    pass

# ============================================================================
# 5. MEMORY AND OBJECT IDENTITY - PRACTICE
# ============================================================================

def explore_memory_behavior():
    """Explore how Python handles memory and object identity."""
    # TODO: Write code to demonstrate:
    # - Object identity with 'is' operator
    # - Memory addresses with id()
    # - Memory usage with sys.getsizeof()
    pass

# ============================================================================
# 6. EXERCISES - COMPLETE THESE!
# ============================================================================

def exercises():
    """Practice exercises for variables and types."""
    
    print("\n" + "="*50)
    print("EXERCISES - COMPLETE THESE!")
    print("="*50)
    
    # Exercise 1: Type conversion
    print("\nExercise 1: Type Conversion")
    # Convert the string "123.45" to a float, then to an integer
    # Your code here:
    # float_value = ...
    # int_value = ...
    
    # Exercise 2: Multiple assignment
    print("\nExercise 2: Multiple Assignment")
    # Swap the values of variables x and y without using a temporary variable
    # Your code here:
    # x, y = 10, 20
    # ... (swap them)
    
    # Exercise 3: Type hints
    print("\nExercise 3: Type Hints")
    # Write a function that takes a list of strings and returns the longest string
    # Include proper type hints
    # Your code here:
    # def find_longest_string(strings: ...) -> ...:
    #     ...
    
    # Exercise 4: Validation
    print("\nExercise 4: Input Validation")
    # Write a function that validates an email address (basic validation)
    # Your code here:
    # def validate_email(email: str) -> bool:
    #     ...

# ============================================================================
# 7. MINI PROJECT: Simple Calculator - BUILD THIS!
# ============================================================================

class SimpleCalculator:
    """A simple calculator with type hints and validation."""
    
    def __init__(self):
        # TODO: Initialize the calculator with a history list
        pass
    
    def add(self, a: Union[int, float], b: Union[int, float]) -> float:
        """Add two numbers."""
        # TODO: Implement addition
        pass
    
    def subtract(self, a: Union[int, float], b: Union[int, float]) -> float:
        """Subtract b from a."""
        # TODO: Implement subtraction
        pass
    
    def multiply(self, a: Union[int, float], b: Union[int, float]) -> float:
        """Multiply two numbers."""
        # TODO: Implement multiplication
        pass
    
    def divide(self, a: Union[int, float], b: Union[int, float]) -> Optional[float]:
        """Divide a by b."""
        # TODO: Implement division with zero check
        pass
    
    def get_history(self) -> List[Tuple[str, Union[int, float]]]:
        """Get calculation history."""
        # TODO: Return a copy of the history
        pass

def test_calculator():
    """Test the SimpleCalculator class."""
    print("\n" + "="*50)
    print("MINI PROJECT: Simple Calculator")
    print("="*50)
    
    # TODO: Create a calculator instance and test all operations
    # calc = SimpleCalculator()
    # print(f"10 + 5 = {calc.add(10, 5)}")
    # etc...

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("Python Fundamentals: Variables and Types - PRACTICE VERSION")
    print("="*60)
    
    # TODO: Uncomment and complete these functions
    # demonstrate_variables()
    # explore_basic_types()
    # demonstrate_type_hints()
    # type_validation_examples()
    # explore_memory_behavior()
    
    # Run exercises
    exercises()
    
    # Run mini project
    test_calculator()
    
    print("\n" + "="*50)
    print("Practice module ready! Fill in the code above.")
    print("="*50)
