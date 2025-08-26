"""
Efficient Coding: Profiling Tools and Techniques
===============================================

This module covers Python profiling tools and techniques to identify
performance bottlenecks and optimize your code.
"""

import time
import cProfile
import pstats
import io
import sys
from typing import List, Dict, Any, Callable
from functools import wraps

# ============================================================================
# 1. BASIC PROFILING WITH TIME
# ============================================================================

def time_function(func: Callable) -> Callable:
    """Decorator to measure function execution time."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"{func.__name__} took {end_time - start_time:.4f} seconds")
        return result
    return wrapper

def demonstrate_basic_profiling():
    """Show basic profiling techniques."""
    
    @time_function
    def slow_function():
        """A deliberately slow function for demonstration."""
        time.sleep(0.1)
        return "Done"
    
    @time_function
    def fast_function():
        """A fast function for comparison."""
        return "Done quickly"
    
    # Test the functions
    print("Basic Profiling Examples:")
    slow_function()
    fast_function()

# ============================================================================
# 2. CPROFILE FOR DETAILED PROFILING
# ============================================================================

def demonstrate_cprofile():
    """Show how to use cProfile for detailed profiling."""
    
    def fibonacci_recursive(n: int) -> int:
        """Recursive Fibonacci - inefficient for demonstration."""
        if n <= 1:
            return n
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)
    
    def fibonacci_iterative(n: int) -> int:
        """Iterative Fibonacci - more efficient."""
        if n <= 1:
            return n
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b
    
    # Profile recursive version
    print("\nProfiling Recursive Fibonacci:")
    profiler = cProfile.Profile()
    profiler.enable()
    result = fibonacci_recursive(30)
    profiler.disable()
    
    # Print stats
    s = io.StringIO()
    stats = pstats.Stats(profiler, stream=s).sort_stats('cumulative')
    stats.print_stats(10)  # Top 10 functions
    print(s.getvalue())
    
    # Profile iterative version
    print("\nProfiling Iterative Fibonacci:")
    profiler = cProfile.Profile()
    profiler.enable()
    result = fibonacci_iterative(30)
    profiler.disable()
    
    s = io.StringIO()
    stats = pstats.Stats(profiler, stream=s).sort_stats('cumulative')
    stats.print_stats(10)
    print(s.getvalue())

# ============================================================================
# 3. LINE-BY-LINE PROFILING
# ============================================================================

def demonstrate_line_profiling():
    """Show line-by-line profiling techniques."""
    
    def process_data(data: List[int]) -> List[int]:
        """Process data with multiple operations."""
        result = []
        for item in data:
            # Simulate some processing
            processed = item * 2
            if processed > 10:
                processed = processed + 5
            result.append(processed)
        return result
    
    # Create test data
    test_data = list(range(1000))
    
    # Profile the function
    profiler = cProfile.Profile()
    profiler.enable()
    result = process_data(test_data)
    profiler.disable()
    
    print("\nLine-by-Line Profiling Example:")
    s = io.StringIO()
    stats = pstats.Stats(profiler, stream=s).sort_stats('time')
    stats.print_stats(5)
    print(s.getvalue())

# ============================================================================
# 4. MEMORY PROFILING
# ============================================================================

def demonstrate_memory_profiling():
    """Show memory profiling techniques."""
    
    import sys
    import gc
    
    def memory_intensive_function():
        """Function that uses a lot of memory."""
        large_list = []
        for i in range(100000):
            large_list.append(f"item_{i}" * 100)
        return len(large_list)
    
    def memory_efficient_function():
        """Function that uses memory efficiently."""
        count = 0
        for i in range(100000):
            count += len(f"item_{i}" * 100)
        return count
    
    # Measure memory usage
    print("\nMemory Profiling Examples:")
    
    # Before function call
    gc.collect()  # Force garbage collection
    initial_memory = sys.getsizeof([])
    
    # Memory intensive
    result1 = memory_intensive_function()
    memory_after_intensive = sys.getsizeof([])
    
    # Memory efficient
    gc.collect()
    result2 = memory_efficient_function()
    memory_after_efficient = sys.getsizeof([])
    
    print(f"Memory intensive function result: {result1}")
    print(f"Memory efficient function result: {result2}")
    print(f"Memory difference: {memory_after_intensive - memory_after_efficient} bytes")

# ============================================================================
# 5. PROFILING DECORATORS
# ============================================================================

def profile_function(sort_by: str = 'cumulative', limit: int = 10):
    """Decorator to profile a function and print statistics."""
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            profiler = cProfile.Profile()
            profiler.enable()
            result = func(*args, **kwargs)
            profiler.disable()
            
            # Print stats
            s = io.StringIO()
            stats = pstats.Stats(profiler, stream=s).sort_stats(sort_by)
            stats.print_stats(limit)
            print(f"\nProfiling results for {func.__name__}:")
            print(s.getvalue())
            
            return result
        return wrapper
    return decorator

@profile_function(sort_by='time', limit=5)
def example_function_to_profile():
    """Example function to demonstrate profiling decorator."""
    result = 0
    for i in range(10000):
        result += i ** 2
    return result

# ============================================================================
# 6. REAL-WORLD PROFILING EXAMPLES
# ============================================================================

def demonstrate_real_world_profiling():
    """Show profiling in real-world scenarios."""
    
    @profile_function()
    def inefficient_data_processing():
        """Inefficient data processing for demonstration."""
        data = []
        for i in range(10000):
            # Inefficient: creating new list each time
            data = data + [i]
        return data
    
    @profile_function()
    def efficient_data_processing():
        """Efficient data processing."""
        data = []
        for i in range(10000):
            # Efficient: using append
            data.append(i)
        return data
    
    print("\nReal-World Profiling Examples:")
    print("Inefficient processing:")
    inefficient_data_processing()
    
    print("\nEfficient processing:")
    efficient_data_processing()

# ============================================================================
# 7. EXERCISES
# ============================================================================

def exercises():
    """Practice exercises for profiling."""
    
    print("\n" + "="*50)
    print("PROFILING EXERCISES")
    print("="*50)
    
    # Exercise 1: Profile a sorting algorithm
    print("\nExercise 1: Profile Sorting Algorithms")
    # Profile bubble sort vs built-in sort
    # Your code here:
    # def bubble_sort(arr):
    #     ...
    # def profile_sorting():
    #     ...
    
    # Exercise 2: Memory profiling
    print("\nExercise 2: Memory Profiling")
    # Compare memory usage of different data structures
    # Your code here:
    # def compare_memory_usage():
    #     ...
    
    # Exercise 3: Function profiling
    print("\nExercise 3: Function Profiling")
    # Profile a function and identify bottlenecks
    # Your code here:
    # def profile_your_function():
    #     ...

# ============================================================================
# 8. MINI PROJECT: Performance Analyzer
# ============================================================================

class PerformanceAnalyzer:
    """A class to analyze performance of different functions."""
    
    def __init__(self):
        self.results = {}
    
    def analyze_function(self, func: Callable, *args, **kwargs) -> Dict[str, Any]:
        """Analyze a function's performance."""
        # Time profiling
        start_time = time.time()
        profiler = cProfile.Profile()
        profiler.enable()
        
        result = func(*args, **kwargs)
        
        profiler.disable()
        end_time = time.time()
        
        # Get profiling stats
        s = io.StringIO()
        stats = pstats.Stats(profiler, stream=s).sort_stats('cumulative')
        stats.print_stats(5)
        
        analysis = {
            'function_name': func.__name__,
            'execution_time': end_time - start_time,
            'profiling_stats': s.getvalue(),
            'result': result
        }
        
        self.results[func.__name__] = analysis
        return analysis
    
    def compare_functions(self, functions: List[Callable], *args, **kwargs):
        """Compare multiple functions."""
        print(f"\nComparing {len(functions)} functions:")
        print("="*60)
        
        for func in functions:
            analysis = self.analyze_function(func, *args, **kwargs)
            print(f"\n{func.__name__}:")
            print(f"  Execution time: {analysis['execution_time']:.4f} seconds")
            print(f"  Profiling stats:\n{analysis['profiling_stats']}")
    
    def get_summary(self) -> Dict[str, Any]:
        """Get a summary of all analyses."""
        if not self.results:
            return {}
        
        fastest = min(self.results.items(), key=lambda x: x[1]['execution_time'])
        slowest = max(self.results.items(), key=lambda x: x[1]['execution_time'])
        
        return {
            'fastest_function': fastest[0],
            'fastest_time': fastest[1]['execution_time'],
            'slowest_function': slowest[0],
            'slowest_time': slowest[1]['execution_time'],
            'speedup_factor': slowest[1]['execution_time'] / fastest[1]['execution_time']
        }

def test_performance_analyzer():
    """Test the PerformanceAnalyzer class."""
    print("\n" + "="*50)
    print("MINI PROJECT: Performance Analyzer")
    print("="*50)
    
    def slow_function(n: int) -> int:
        """A slow function for testing."""
        result = 0
        for i in range(n):
            result += i ** 2
        return result
    
    def fast_function(n: int) -> int:
        """A faster function for testing."""
        return sum(i ** 2 for i in range(n))
    
    analyzer = PerformanceAnalyzer()
    analyzer.compare_functions([slow_function, fast_function], 1000)
    
    summary = analyzer.get_summary()
    print(f"\nSummary:")
    print(f"Fastest: {summary['fastest_function']} ({summary['fastest_time']:.4f}s)")
    print(f"Slowest: {summary['slowest_function']} ({summary['slowest_time']:.4f}s)")
    print(f"Speedup factor: {summary['speedup_factor']:.2f}x")

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("Efficient Coding: Profiling Tools and Techniques")
    print("="*60)
    
    # Run demonstrations
    demonstrate_basic_profiling()
    demonstrate_cprofile()
    demonstrate_line_profiling()
    demonstrate_memory_profiling()
    demonstrate_real_world_profiling()
    
    # Test profiling decorator
    example_function_to_profile()
    
    # Run exercises
    exercises()
    
    # Run mini project
    test_performance_analyzer()
    
    print("\n" + "="*50)
    print("Profiling module completed! Practice the exercises above.")
    print("="*50)
