"""
Python Fundamentals: Variables and Types
========================================

This module covers Python's basic data types, variables, and type hints.
Understanding these concepts is crucial for writing efficient Python code.
"""

from typing import Any, List, Dict, Tuple, Optional, Union
import sys

# ============================================================================
# 1. VARIABLES AND ASSIGNMENT
# ============================================================================

def demonstrate_variables():
    """Demonstrate variable assignment and naming conventions."""
    
    # Python uses dynamic typing - variables can hold different types
    x = 42          # integer
    x = "hello"     # now it's a string
    x = [1, 2, 3]   # now it's a list
    
    # Variable naming conventions (PEP 8)
    user_name = "john_doe"      # snake_case for variables
    MAX_CONNECTIONS = 100       # UPPER_CASE for constants
    _private_var = "hidden"     # underscore prefix for "private"
    
    # Multiple assignment
    a, b, c = 1, 2, 3
    x = y = z = 0  # all point to the same object
    
    # Unpacking
    coordinates = (10, 20)
    x_coord, y_coord = coordinates
    
    print(f"Multiple assignment: a={a}, b={b}, c={c}")
    print(f"Unpacking: x={x_coord}, y={y_coord}")

# ============================================================================
# 2. BASIC DATA TYPES
# ============================================================================

def explore_basic_types():
    """Explore Python's basic data types and their characteristics."""
    
    # Numeric types
    integer_num = 42
    float_num = 3.14159
    complex_num = 3 + 4j
    
    # Boolean type
    is_valid = True
    is_error = False
    
    # String type
    simple_string = "Hello, World!"
    multi_line = """
    This is a
    multi-line string
    """
    f_string = f"The answer is {integer_num}"
    
    # None type (null in other languages)
    empty_value = None
    
    print(f"Integer: {integer_num} (type: {type(integer_num)})")
    print(f"Float: {float_num} (type: {type(float_num)})")
    print(f"Complex: {complex_num} (type: {type(complex_num)})")
    print(f"Boolean: {is_valid} (type: {type(is_valid)})")
    print(f"String: {simple_string} (type: {type(simple_string)})")
    print(f"None: {empty_value} (type: {type(empty_value)})")

# ============================================================================
# 3. TYPE HINTS (Python 3.5+)
# ============================================================================

def demonstrate_type_hints():
    """Show how to use type hints for better code documentation."""
    
    # Basic type hints
    def greet(name: str) -> str:
        return f"Hello, {name}!"
    
    def calculate_area(length: float, width: float) -> float:
        return length * width
    
    # Complex type hints
    def process_numbers(numbers: List[int]) -> List[int]:
        return [n * 2 for n in numbers]
    
    def get_user_info(user_id: int) -> Optional[Dict[str, Any]]:
        # Simulate database lookup
        if user_id == 1:
            return {"id": 1, "name": "John", "email": "john@example.com"}
        return None
    
    def flexible_function(value: Union[str, int, float]) -> str:
        return str(value)
    
    # Using the functions
    result1 = greet("Alice")
    result2 = calculate_area(5.5, 3.2)
    result3 = process_numbers([1, 2, 3, 4, 5])
    result4 = get_user_info(1)
    result5 = flexible_function(42)
    
    print(f"Greet: {result1}")
    print(f"Area: {result2}")
    print(f"Processed numbers: {result3}")
    print(f"User info: {result4}")
    print(f"Flexible: {result5}")

# ============================================================================
# 4. TYPE CHECKING AND VALIDATION
# ============================================================================

def type_validation_examples():
    """Show how to validate types and handle type-related issues."""
    
    def safe_divide(a: Union[int, float], b: Union[int, float]) -> Optional[float]:
        """Safely divide two numbers with type checking."""
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            raise TypeError("Both arguments must be numbers")
        
        if b == 0:
            return None
        
        return a / b
    
    def validate_age(age: Any) -> int:
        """Validate and convert age to integer."""
        if isinstance(age, str):
            try:
                age = int(age)
            except ValueError:
                raise ValueError("Age must be a valid number")
        
        if not isinstance(age, int):
            raise TypeError("Age must be an integer")
        
        if age < 0 or age > 150:
            raise ValueError("Age must be between 0 and 150")
        
        return age
    
    # Test the functions
    try:
        result1 = safe_divide(10, 2)
        result2 = safe_divide(10, 0)
        result3 = validate_age("25")
        result4 = validate_age(30)
        
        print(f"Safe divide (10/2): {result1}")
        print(f"Safe divide (10/0): {result2}")
        print(f"Validated age (string): {result3}")
        print(f"Validated age (int): {result4}")
        
    except (TypeError, ValueError) as e:
        print(f"Error: {e}")

# ============================================================================
# 5. MEMORY AND OBJECT IDENTITY
# ============================================================================

def explore_memory_behavior():
    """Explore how Python handles memory and object identity."""
    
    # Immutable objects
    a = 42
    b = 42
    print(f"a is b (integers): {a is b}")  # True - same object
    
    # Mutable objects
    list1 = [1, 2, 3]
    list2 = [1, 2, 3]
    print(f"list1 is list2: {list1 is list2}")  # False - different objects
    print(f"list1 == list2: {list1 == list2}")  # True - same values
    
    # Object identity
    print(f"id(a): {id(a)}")
    print(f"id(b): {id(b)}")
    print(f"id(list1): {id(list1)}")
    print(f"id(list2): {id(list2)}")
    
    # Memory size
    print(f"Size of integer 42: {sys.getsizeof(42)} bytes")
    print(f"Size of string 'hello': {sys.getsizeof('hello')} bytes")
    print(f"Size of list [1,2,3]: {sys.getsizeof([1,2,3])} bytes")

# ============================================================================
# 6. EXERCISES
# ============================================================================

def exercises():
    """Practice exercises for variables and types."""
    
    print("\n" + "="*50)
    print("EXERCISES")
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
# 7. MINI PROJECT: Simple Calculator
# ============================================================================

class SimpleCalculator:
    """A simple calculator with type hints and validation."""
    
    def __init__(self):
        self.history: List[Tuple[str, Union[int, float]]] = []
    
    def add(self, a: Union[int, float], b: Union[int, float]) -> float:
        """Add two numbers."""
        result = float(a + b)
        self.history.append((f"{a} + {b}", result))
        return result
    
    def subtract(self, a: Union[int, float], b: Union[int, float]) -> float:
        """Subtract b from a."""
        result = float(a - b)
        self.history.append((f"{a} - {b}", result))
        return result
    
    def multiply(self, a: Union[int, float], b: Union[int, float]) -> float:
        """Multiply two numbers."""
        result = float(a * b)
        self.history.append((f"{a} * {b}", result))
        return result
    
    def divide(self, a: Union[int, float], b: Union[int, float]) -> Optional[float]:
        """Divide a by b."""
        if b == 0:
            return None
        result = float(a / b)
        self.history.append((f"{a} / {b}", result))
        return result
    
    def get_history(self) -> List[Tuple[str, Union[int, float]]]:
        """Get calculation history."""
        return self.history.copy()

def test_calculator():
    """Test the SimpleCalculator class."""
    calc = SimpleCalculator()
    
    print("\n" + "="*50)
    print("MINI PROJECT: Simple Calculator")
    print("="*50)
    
    print(f"10 + 5 = {calc.add(10, 5)}")
    print(f"10 - 5 = {calc.subtract(10, 5)}")
    print(f"10 * 5 = {calc.multiply(10, 5)}")
    print(f"10 / 5 = {calc.divide(10, 5)}")
    print(f"10 / 0 = {calc.divide(10, 0)}")
    
    print("\nCalculation History:")
    for operation, result in calc.get_history():
        print(f"  {operation} = {result}")

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("Python Fundamentals: Variables and Types")
    print("="*50)
    
    # Run demonstrations
    demonstrate_variables()
    print("\n" + "-"*30)
    
    explore_basic_types()
    print("\n" + "-"*30)
    
    demonstrate_type_hints()
    print("\n" + "-"*30)
    
    type_validation_examples()
    print("\n" + "-"*30)
    
    explore_memory_behavior()
    
    # Run exercises
    exercises()
    
    # Run mini project
    test_calculator()
    
    print("\n" + "="*50)
    print("Module completed! Practice the exercises above.")
    print("="*50)
