"""
Efficient Coding: Profiling Tools and Techniques - PRACTICE VERSION
=================================================================

This is a blank version for you to practice profiling techniques.
Fill in the functions and complete the exercises!
"""

import time
import cProfile
import pstats
import io
import sys
from typing import List, Dict, Any, Callable
from functools import wraps

# ============================================================================
# 1. BASIC PROFILING WITH TIME - PRACTICE
# ============================================================================

def time_function(func: Callable) -> Callable:
    """Decorator to measure function execution time."""
    # TODO: Implement a decorator that measures and prints execution time
    # Hint: Use time.time() to get start and end times
    pass

def demonstrate_basic_profiling():
    """Show basic profiling techniques."""
    # TODO: Create two functions (one slow, one fast) and profile them
    # Use the time_function decorator you created above
    pass

# ============================================================================
# 2. CPROFILE FOR DETAILED PROFILING - PRACTICE
# ============================================================================

def demonstrate_cprofile():
    """Show how to use cProfile for detailed profiling."""
    
    def inefficient_function(n: int) -> int:
        """Create an inefficient function to profile."""
        # TODO: Create a function that's inefficient (e.g., nested loops)
        pass
    
    def efficient_function(n: int) -> int:
        """Create an efficient version of the same function."""
        # TODO: Create an efficient version of the above function
        pass
    
    # TODO: Profile both functions using cProfile
    # 1. Create a profiler instance
    # 2. Enable profiling
    # 3. Call the function
    # 4. Disable profiling
    # 5. Print the stats

# ============================================================================
# 3. LINE-BY-LINE PROFILING - PRACTICE
# ============================================================================

def demonstrate_line_profiling():
    """Show line-by-line profiling techniques."""
    
    def process_data(data: List[int]) -> List[int]:
        """Process data with multiple operations."""
        # TODO: Create a function that processes data
        # Include multiple operations that can be profiled
        pass
    
    # TODO: Profile this function and show which lines take the most time

# ============================================================================
# 4. MEMORY PROFILING - PRACTICE
# ============================================================================

def demonstrate_memory_profiling():
    """Show memory profiling techniques."""
    
    def memory_intensive_function():
        """Function that uses a lot of memory."""
        # TODO: Create a function that uses a lot of memory
        # (e.g., creates large lists, strings, etc.)
        pass
    
    def memory_efficient_function():
        """Function that uses memory efficiently."""
        # TODO: Create an efficient version that does the same thing
        # but uses less memory
        pass
    
    # TODO: Compare memory usage of both functions
    # Use sys.getsizeof() and gc.collect()

# ============================================================================
# 5. PROFILING DECORATORS - PRACTICE
# ============================================================================

def profile_function(sort_by: str = 'cumulative', limit: int = 10):
    """Decorator to profile a function and print statistics."""
    # TODO: Create a decorator that:
    # 1. Profiles a function using cProfile
    # 2. Prints statistics sorted by the specified criteria
    # 3. Limits output to the specified number of lines
    pass

# ============================================================================
# 6. EXERCISES - COMPLETE THESE!
# ============================================================================

def exercises():
    """Practice exercises for profiling."""
    
    print("\n" + "="*50)
    print("PROFILING EXERCISES - COMPLETE THESE!")
    print("="*50)
    
    # Exercise 1: Profile sorting algorithms
    print("\nExercise 1: Profile Sorting Algorithms")
    # Create and profile bubble sort vs built-in sort
    # Your code here:
    # def bubble_sort(arr):
    #     ...
    # def profile_sorting():
    #     ...
    
    # Exercise 2: Memory profiling challenge
    print("\nExercise 2: Memory Profiling Challenge")
    # Compare memory usage of list vs generator for large datasets
    # Your code here:
    # def compare_list_vs_generator():
    #     ...
    
    # Exercise 3: Function optimization
    print("\nExercise 3: Function Optimization")
    # Profile a function, identify bottlenecks, and optimize it
    # Your code here:
    # def optimize_function():
    #     ...

# ============================================================================
# 7. MINI PROJECT: Performance Analyzer - BUILD THIS!
# ============================================================================

class PerformanceAnalyzer:
    """A class to analyze performance of different functions."""
    
    def __init__(self):
        # TODO: Initialize the analyzer
        pass
    
    def analyze_function(self, func: Callable, *args, **kwargs) -> Dict[str, Any]:
        """Analyze a function's performance."""
        # TODO: Implement function analysis that returns:
        # - Execution time
        # - Profiling statistics
        # - Function result
        pass
    
    def compare_functions(self, functions: List[Callable], *args, **kwargs):
        """Compare multiple functions."""
        # TODO: Compare multiple functions and show their performance
        pass
    
    def get_summary(self) -> Dict[str, Any]:
        """Get a summary of all analyses."""
        # TODO: Return summary statistics including fastest/slowest functions
        pass

def test_performance_analyzer():
    """Test the PerformanceAnalyzer class."""
    print("\n" + "="*50)
    print("MINI PROJECT: Performance Analyzer")
    print("="*50)
    
    # TODO: Create test functions and use the analyzer to compare them
    # def test_function_1():
    #     ...
    # def test_function_2():
    #     ...
    # analyzer = PerformanceAnalyzer()
    # analyzer.compare_functions([test_function_1, test_function_2], 1000)

# ============================================================================
# ADDITIONAL CHALLENGES - TRY THESE!
# ============================================================================

def additional_challenges():
    """Additional profiling challenges."""
    
    print("\n" + "="*50)
    print("ADDITIONAL CHALLENGES")
    print("="*50)
    
    # Challenge 1: Web scraping performance
    print("\nChallenge 1: Web Scraping Performance")
    # Profile different approaches to web scraping
    # Your code here:
    # def profile_web_scraping():
    #     ...
    
    # Challenge 2: Database query optimization
    print("\nChallenge 2: Database Query Optimization")
    # Profile different database query patterns
    # Your code here:
    # def profile_database_queries():
    #     ...
    
    # Challenge 3: Image processing performance
    print("\nChallenge 3: Image Processing Performance")
    # Profile different image processing approaches
    # Your code here:
    # def profile_image_processing():
    #     ...

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("Efficient Coding: Profiling Tools and Techniques - PRACTICE VERSION")
    print("="*70)
    
    # TODO: Uncomment and complete these functions
    # demonstrate_basic_profiling()
    # demonstrate_cprofile()
    # demonstrate_line_profiling()
    # demonstrate_memory_profiling()
    
    # Run exercises
    exercises()
    
    # Run mini project
    test_performance_analyzer()
    
    # Run additional challenges
    additional_challenges()
    
    print("\n" + "="*50)
    print("Practice module ready! Fill in the code above.")
    print("="*50)
