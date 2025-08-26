"""
Python Fundamentals: Functions - PRACTICE VERSION
================================================

This is a blank version for you to practice coding functions,
decorators, and advanced function concepts.
"""

from typing import Any, List, Dict, Tuple, Optional, Union, Callable
import time

# ============================================================================
# 1. BASIC FUNCTION DEFINITIONS - PRACTICE
# ============================================================================

def demonstrate_basic_functions():
    """Demonstrate basic function definitions and usage."""
    
    # TODO: Write functions that demonstrate:
    # - Simple function with parameters
    # - Function with default arguments
    # - Function with variable arguments (*args)
    # - Function with keyword arguments (**kwargs)
    # - Function with return values
    pass

# ============================================================================
# 2. FUNCTION PARAMETERS - PRACTICE
# ============================================================================

def demonstrate_parameters():
    """Show different types of function parameters."""
    
    # TODO: Write functions that demonstrate:
    # - Positional arguments
    # - Keyword arguments
    # - Default parameters
    # - *args (variable positional arguments)
    # - **kwargs (variable keyword arguments)
    # - Parameter order rules
    pass

# ============================================================================
# 3. LAMBDA FUNCTIONS - PRACTICE
# ============================================================================

def demonstrate_lambdas():
    """Show how to use lambda functions."""
    
    # TODO: Write lambda functions for:
    # - Simple mathematical operations
    # - Sorting with key functions
    # - Filtering with lambda
    # - Mapping with lambda
    pass

# ============================================================================
# 4. DECORATORS - PRACTICE
# ============================================================================

def demonstrate_decorators():
    """Show how to create and use decorators."""
    
    # TODO: Write decorators that:
    # - Measure execution time
    # - Cache function results
    # - Validate function arguments
    # - Log function calls
    # - Retry failed operations
    pass

# ============================================================================
# 5. ADVANCED FUNCTION CONCEPTS - PRACTICE
# ============================================================================

def demonstrate_advanced_concepts():
    """Show advanced function concepts."""
    
    # TODO: Write code that demonstrates:
    # - Closures
    # - Function factories
    # - Higher-order functions
    # - Partial functions
    # - Function composition
    pass

# ============================================================================
# 6. EXERCISES - COMPLETE THESE!
# ============================================================================

def exercises():
    """Practice exercises for functions."""
    
    print("\n" + "="*50)
    print("EXERCISES - COMPLETE THESE!")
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
# 7. MINI PROJECT: Function Pipeline - BUILD THIS!
# ============================================================================

class FunctionPipeline:
    """A pipeline that processes data through multiple functions."""
    
    def __init__(self):
        # TODO: Initialize the pipeline with an empty list of functions
        pass
    
    def add_function(self, func: Callable) -> 'FunctionPipeline':
        """Add a function to the pipeline."""
        # TODO: Add function to pipeline and return self for chaining
        pass
    
    def process(self, data: Any) -> Any:
        """Process data through all functions in the pipeline."""
        # TODO: Apply each function in sequence to the data
        pass
    
    def clear(self):
        """Clear all functions from the pipeline."""
        # TODO: Reset the pipeline
        pass

def test_pipeline():
    """Test the FunctionPipeline class."""
    print("\n" + "="*50)
    print("MINI PROJECT: Function Pipeline")
    print("="*50)
    
    # TODO: Create a pipeline and test it with various functions
    # pipeline = FunctionPipeline()
    # pipeline.add_function(str.upper).add_function(lambda x: x + "!")
    # result = pipeline.process("hello")
    # print(f"Pipeline result: {result}")

# ============================================================================
# ADDITIONAL CHALLENGES - TRY THESE!
# ============================================================================

def additional_challenges():
    """Additional coding challenges for practice."""
    
    print("\n" + "="*50)
    print("ADDITIONAL CHALLENGES")
    print("="*50)
    
    # Challenge 1: Memoization decorator
    print("\nChallenge 1: Memoization Decorator")
    # Write a decorator that caches function results
    # Your code here:
    # def memoize(func):
    #     ...
    
    # Challenge 2: Function validator
    print("\nChallenge 2: Function Validator")
    # Write a decorator that validates function arguments
    # Your code here:
    # def validate_args(*validators):
    #     ...
    
    # Challenge 3: Async-like decorator
    print("\nChallenge 3: Async-like Decorator")
    # Write a decorator that makes functions run in a thread
    # Your code here:
    # def async_run(func):
    #     ...

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("Python Fundamentals: Functions - PRACTICE VERSION")
    print("="*60)
    
    # TODO: Uncomment and complete these functions
    # demonstrate_basic_functions()
    # demonstrate_parameters()
    # demonstrate_lambdas()
    # demonstrate_decorators()
    # demonstrate_advanced_concepts()
    
    # Run exercises
    exercises()
    
    # Run mini project
    test_pipeline()
    
    # Run additional challenges
    additional_challenges()
    
    print("\n" + "="*50)
    print("Practice module ready! Fill in the code above.")
    print("="*50)
