"""
Python Fundamentals: Functions
=============================

This module covers Python functions, including definitions, parameters,
decorators, and advanced function concepts.
"""

from typing import Any, List, Dict, Tuple, Optional, Union, Callable
import time
import functools

# ============================================================================
# 1. BASIC FUNCTION DEFINITIONS
# ============================================================================

def demonstrate_basic_functions():
    """Demonstrate basic function definitions and usage."""
    
    # Simple function
    def greet(name: str) -> str:
        """Return a greeting message."""
        return f"Hello, {name}!"
    
    # Function with multiple parameters
    def calculate_area(length: float, width: float) -> float:
        """Calculate the area of a rectangle."""
        return length * width
    
    # Function with default arguments
    def create_user(name: str, age: int = 18, city: str = "Unknown") -> Dict[str, Any]:
        """Create a user dictionary with optional parameters."""
        return {
            "name": name,
            "age": age,
            "city": city
        }
    
    # Test the functions
    print("Basic Function Examples:")
    print("-" * 30)
    print(f"Greet: {greet('Alice')}")
    print(f"Area: {calculate_area(5.5, 3.2)}")
    print(f"User: {create_user('Bob')}")
    print(f"User with age: {create_user('Charlie', 25)}")
    print(f"User with all params: {create_user('David', 30, 'New York')}")

# ============================================================================
# 2. FUNCTION PARAMETERS
# ============================================================================

def demonstrate_parameters():
    """Show different types of function parameters."""
    
    # *args - variable positional arguments
    def sum_all(*args: int) -> int:
        """Sum all provided numbers."""
        return sum(args)
    
    # **kwargs - variable keyword arguments
    def print_info(**kwargs: Any) -> None:
        """Print all keyword arguments."""
        for key, value in kwargs.items():
            print(f"{key}: {value}")
    
    # Mixed parameters
    def complex_function(name: str, age: int, *args: str, **kwargs: Any) -> Dict[str, Any]:
        """Function with all types of parameters."""
        result = {"name": name, "age": age}
        if args:
            result["args"] = list(args)
        if kwargs:
            result["kwargs"] = kwargs
        return result
    
    print("\nFunction Parameters:")
    print("-" * 20)
    print(f"Sum all: {sum_all(1, 2, 3, 4, 5)}")
    print("Print info:")
    print_info(name="Alice", age=25, city="Boston", job="Engineer")
    print(f"Complex function: {complex_function('Bob', 30, 'arg1', 'arg2', city='NYC', job='Developer')}")

# ============================================================================
# 3. LAMBDA FUNCTIONS
# ============================================================================

def demonstrate_lambdas():
    """Show how to use lambda functions."""
    
    # Basic lambda functions
    square = lambda x: x ** 2
    add = lambda x, y: x + y
    is_even = lambda x: x % 2 == 0
    
    # Lambda with conditional
    absolute = lambda x: x if x >= 0 else -x
    
    # Lambda for sorting
    students = [
        {"name": "Alice", "grade": 85},
        {"name": "Bob", "grade": 92},
        {"name": "Charlie", "grade": 78}
    ]
    
    # Sort by grade
    sorted_by_grade = sorted(students, key=lambda s: s["grade"])
    
    # Sort by name
    sorted_by_name = sorted(students, key=lambda s: s["name"])
    
    print("\nLambda Functions:")
    print("-" * 20)
    print(f"Square of 5: {square(5)}")
    print(f"Add 3 and 7: {add(3, 7)}")
    print(f"Is 6 even? {is_even(6)}")
    print(f"Absolute of -10: {absolute(-10)}")
    print(f"Sorted by grade: {sorted_by_grade}")
    print(f"Sorted by name: {sorted_by_name}")

# ============================================================================
# 4. DECORATORS
# ============================================================================

def demonstrate_decorators():
    """Show how to create and use decorators."""
    
    # Simple decorator
    def timer(func: Callable) -> Callable:
        """Decorator to measure function execution time."""
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            start_time = time.time()
            result = func(*args, **kwargs)
            end_time = time.time()
            print(f"{func.__name__} took {end_time - start_time:.4f} seconds")
            return result
        return wrapper
    
    # Decorator with parameters
    def repeat(times: int) -> Callable:
        """Decorator to repeat a function multiple times."""
        def decorator(func: Callable) -> Callable:
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                for _ in range(times):
                    result = func(*args, **kwargs)
                return result
            return wrapper
        return decorator
    
    # Decorator for caching
    def cache(func: Callable) -> Callable:
        """Simple caching decorator."""
        cache_data = {}
        
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            key = str(args) + str(sorted(kwargs.items()))
            if key not in cache_data:
                cache_data[key] = func(*args, **kwargs)
            return cache_data[key]
        return wrapper
    
    # Test decorators
    @timer
    def slow_function():
        """A function that takes time to execute."""
        time.sleep(0.1)
        return "Done"
    
    @repeat(3)
    def greet_decorated(name: str) -> str:
        """Greet function with repeat decorator."""
        print(f"Hello, {name}!")
        return f"Greeted {name}"
    
    @cache
    def fibonacci(n: int) -> int:
        """Calculate Fibonacci number (inefficient for demonstration)."""
        if n <= 1:
            return n
        return fibonacci(n - 1) + fibonacci(n - 2)
    
    print("\nDecorators:")
    print("-" * 15)
    slow_function()
    greet_decorated("Alice")
    print(f"Fibonacci(10): {fibonacci(10)}")
    print(f"Fibonacci(10) again (cached): {fibonacci(10)}")

# ============================================================================
# 5. ADVANCED FUNCTION CONCEPTS
# ============================================================================

def demonstrate_advanced_concepts():
    """Show advanced function concepts."""
    
    # Closures
    def outer_function(x: int) -> Callable:
        """Create a closure."""
        def inner_function(y: int) -> int:
            return x + y
        return inner_function
    
    # Function factories
    def create_multiplier(factor: int) -> Callable:
        """Create a function that multiplies by a factor."""
        def multiplier(value: int) -> int:
            return value * factor
        return multiplier
    
    # Higher-order functions
    def apply_operation(func: Callable, values: List[int]) -> List[int]:
        """Apply a function to a list of values."""
        return [func(value) for value in values]
    
    # Partial functions
    from functools import partial
    
    def power(base: int, exponent: int) -> int:
        """Calculate base raised to exponent."""
        return base ** exponent
    
    square_partial = partial(power, exponent=2)
    cube_partial = partial(power, exponent=3)
    
    print("\nAdvanced Function Concepts:")
    print("-" * 30)
    
    # Test closures
    add_five = outer_function(5)
    print(f"Closure result: {add_five(3)}")
    
    # Test function factories
    double = create_multiplier(2)
    triple = create_multiplier(3)
    print(f"Double 5: {double(5)}")
    print(f"Triple 5: {triple(5)}")
    
    # Test higher-order functions
    numbers = [1, 2, 3, 4, 5]
    squared = apply_operation(lambda x: x**2, numbers)
    doubled = apply_operation(lambda x: x*2, numbers)
    print(f"Numbers: {numbers}")
    print(f"Squared: {squared}")
    print(f"Doubled: {doubled}")
    
    # Test partial functions
    print(f"Square of 4: {square_partial(4)}")
    print(f"Cube of 3: {cube_partial(3)}")

# ============================================================================
# 6. FUNCTION COMPOSITION
# ============================================================================

def demonstrate_function_composition():
    """Show function composition techniques."""
    
    def compose(*functions: Callable) -> Callable:
        """Compose multiple functions."""
        def inner(arg):
            result = arg
            for func in reversed(functions):
                result = func(result)
            return result
        return inner
    
    # Example functions
    def add_one(x: int) -> int:
        return x + 1
    
    def multiply_by_two(x: int) -> int:
        return x * 2
    
    def square(x: int) -> int:
        return x ** 2
    
    # Compose functions
    composed = compose(square, multiply_by_two, add_one)
    
    print("\nFunction Composition:")
    print("-" * 25)
    print(f"Original value: 3")
    print(f"Step 1 (add_one): {add_one(3)}")
    print(f"Step 2 (multiply_by_two): {multiply_by_two(add_one(3))}")
    print(f"Step 3 (square): {square(multiply_by_two(add_one(3)))}")
    print(f"Composed result: {composed(3)}")

# ============================================================================
# 7. EXERCISES
# ============================================================================

def exercises():
    """Practice exercises for functions."""
    
    print("\n" + "="*50)
    print("FUNCTION EXERCISES")
    print("="*50)
    
    # Exercise 1: Calculator functions
    print("\nExercise 1: Calculator Functions")
    # Write functions for basic math operations (add, subtract, multiply, divide)
    # Include error handling for division by zero
    # Your code here:
    # def add(a: float, b: float) -> float:
    #     ...
    
    # Exercise 2: List processing functions
    print("\nExercise 2: List Processing")
    # Write functions to find min, max, average of a list
    # Your code here:
    # def find_min(numbers: List[float]) -> float:
    #     ...
    
    # Exercise 3: Decorator challenge
    print("\nExercise 3: Decorator Challenge")
    # Create a decorator that limits function execution time
    # Your code here:
    # def timeout(seconds: int):
    #     ...
    
    # Exercise 4: Function composition
    print("\nExercise 4: Function Composition")
    # Write a function that composes multiple functions
    # Your code here:
    # def compose(*functions):
    #     ...

# ============================================================================
# 8. MINI PROJECT: Function Pipeline
# ============================================================================

class FunctionPipeline:
    """A pipeline that processes data through multiple functions."""
    
    def __init__(self):
        self.functions = []
    
    def add_function(self, func: Callable) -> 'FunctionPipeline':
        """Add a function to the pipeline."""
        self.functions.append(func)
        return self
    
    def process(self, data: Any) -> Any:
        """Process data through all functions in the pipeline."""
        result = data
        for func in self.functions:
            result = func(result)
        return result
    
    def clear(self):
        """Clear all functions from the pipeline."""
        self.functions.clear()

def test_pipeline():
    """Test the FunctionPipeline class."""
    print("\n" + "="*50)
    print("MINI PROJECT: Function Pipeline")
    print("="*50)
    
    # Create a pipeline
    pipeline = FunctionPipeline()
    
    # Add functions to the pipeline
    pipeline.add_function(str.upper) \
           .add_function(lambda x: x + "!") \
           .add_function(lambda x: f"Processed: {x}")
    
    # Test the pipeline
    result = pipeline.process("hello world")
    print(f"Pipeline result: {result}")
    
    # Create a mathematical pipeline
    math_pipeline = FunctionPipeline()
    math_pipeline.add_function(lambda x: x * 2) \
                 .add_function(lambda x: x + 10) \
                 .add_function(lambda x: x ** 2)
    
    result = math_pipeline.process(5)
    print(f"Math pipeline result: {result}")

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("Python Fundamentals: Functions")
    print("="*40)
    
    # Run demonstrations
    demonstrate_basic_functions()
    demonstrate_parameters()
    demonstrate_lambdas()
    demonstrate_decorators()
    demonstrate_advanced_concepts()
    demonstrate_function_composition()
    
    # Run exercises
    exercises()
    
    # Run mini project
    test_pipeline()
    
    print("\n" + "="*50)
    print("Functions module completed! Practice the exercises above.")
    print("="*50)
