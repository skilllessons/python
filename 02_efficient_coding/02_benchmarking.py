"""
Efficient Coding: Benchmarking and Performance Measurement
========================================================

This module covers benchmarking techniques and performance measurement
tools to compare different implementations and optimize code.
"""

import time
import timeit
import cProfile
import pstats
import io
import statistics
from typing import Callable, List, Dict, Any, Tuple
from functools import wraps
import matplotlib.pyplot as plt

# ============================================================================
# 1. BASIC BENCHMARKING WITH TIME
# ============================================================================

def basic_benchmarking():
    """Show basic benchmarking techniques using time module."""
    
    def slow_function():
        """A deliberately slow function."""
        result = 0
        for i in range(1000000):
            result += i
        return result
    
    def fast_function():
        """A faster implementation."""
        return sum(range(1000000))
    
    print("Basic Benchmarking:")
    print("-" * 25)
    
    # Time the slow function
    start_time = time.time()
    result1 = slow_function()
    slow_time = time.time() - start_time
    
    # Time the fast function
    start_time = time.time()
    result2 = fast_function()
    fast_time = time.time() - start_time
    
    print(f"Slow function: {slow_time:.4f} seconds")
    print(f"Fast function: {fast_time:.4f} seconds")
    print(f"Speedup: {slow_time/fast_time:.2f}x")
    print(f"Results equal: {result1 == result2}")

# ============================================================================
# 2. TIMEIT MODULE FOR PRECISE MEASUREMENT
# ============================================================================

def demonstrate_timeit():
    """Show how to use the timeit module for precise measurements."""
    
    # Define functions to test
    def list_comprehension():
        return [x**2 for x in range(1000)]
    
    def for_loop():
        result = []
        for x in range(1000):
            result.append(x**2)
        return result
    
    def map_function():
        return list(map(lambda x: x**2, range(1000)))
    
    print("\nTimeit Benchmarking:")
    print("-" * 25)
    
    # Test each function
    functions = [
        ("List Comprehension", list_comprehension),
        ("For Loop", for_loop),
        ("Map Function", map_function)
    ]
    
    results = {}
    for name, func in functions:
        # Run the function multiple times and get the best time
        time_taken = timeit.timeit(func, number=1000)
        results[name] = time_taken
        print(f"{name}: {time_taken:.6f} seconds")
    
    # Find the fastest
    fastest = min(results.items(), key=lambda x: x[1])
    print(f"\nFastest: {fastest[0]} ({fastest[1]:.6f} seconds)")

# ============================================================================
# 3. BENCHMARKING DECORATOR
# ============================================================================

def benchmark(repetitions: int = 1000):
    """Decorator to benchmark function performance."""
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Run the function multiple times
            times = []
            for _ in range(repetitions):
                start_time = time.perf_counter()
                result = func(*args, **kwargs)
                end_time = time.perf_counter()
                times.append(end_time - start_time)
            
            # Calculate statistics
            mean_time = statistics.mean(times)
            std_time = statistics.stdev(times) if len(times) > 1 else 0
            min_time = min(times)
            max_time = max(times)
            
            print(f"\nBenchmark results for {func.__name__}:")
            print(f"  Mean time: {mean_time:.6f} seconds")
            print(f"  Std dev:   {std_time:.6f} seconds")
            print(f"  Min time:  {min_time:.6f} seconds")
            print(f"  Max time:  {max_time:.6f} seconds")
            print(f"  Repetitions: {repetitions}")
            
            return result
        return wrapper
    return decorator

# ============================================================================
# 4. COMPARATIVE BENCHMARKING
# ============================================================================

class BenchmarkSuite:
    """A class to run comparative benchmarks."""
    
    def __init__(self):
        self.results = {}
    
    def add_function(self, name: str, func: Callable, *args, **kwargs):
        """Add a function to the benchmark suite."""
        self.results[name] = {
            'function': func,
            'args': args,
            'kwargs': kwargs,
            'times': []
        }
    
    def run_benchmark(self, repetitions: int = 1000):
        """Run benchmarks for all functions."""
        print(f"Running benchmarks with {repetitions} repetitions...")
        print("=" * 50)
        
        for name, data in self.results.items():
            times = []
            for _ in range(repetitions):
                start_time = time.perf_counter()
                data['function'](*data['args'], **data['kwargs'])
                end_time = time.perf_counter()
                times.append(end_time - start_time)
            
            data['times'] = times
            mean_time = statistics.mean(times)
            data['mean_time'] = mean_time
            data['std_time'] = statistics.stdev(times) if len(times) > 1 else 0
        
        self._print_results()
    
    def _print_results(self):
        """Print benchmark results."""
        # Sort by mean time
        sorted_results = sorted(self.results.items(), key=lambda x: x[1]['mean_time'])
        
        print("\nBenchmark Results:")
        print("-" * 50)
        print(f"{'Function':<20} {'Mean (s)':<12} {'Std (s)':<12} {'Speedup':<10}")
        print("-" * 50)
        
        fastest_time = sorted_results[0][1]['mean_time']
        
        for name, data in sorted_results:
            speedup = fastest_time / data['mean_time']
            print(f"{name:<20} {data['mean_time']:<12.6f} {data['std_time']:<12.6f} {speedup:<10.2f}x")
    
    def plot_results(self):
        """Plot benchmark results."""
        names = list(self.results.keys())
        mean_times = [self.results[name]['mean_time'] for name in names]
        
        plt.figure(figsize=(10, 6))
        plt.bar(names, mean_times)
        plt.title('Function Performance Comparison')
        plt.xlabel('Function')
        plt.ylabel('Mean Execution Time (seconds)')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

# ============================================================================
# 5. MEMORY BENCHMARKING
# ============================================================================

def demonstrate_memory_benchmarking():
    """Show memory usage benchmarking."""
    
    import sys
    import gc
    
    def measure_memory_usage(func: Callable, *args, **kwargs) -> Tuple[float, Any]:
        """Measure memory usage of a function."""
        # Force garbage collection
        gc.collect()
        
        # Get initial memory usage
        initial_memory = sys.getsizeof([])
        
        # Run the function
        result = func(*args, **kwargs)
        
        # Get final memory usage
        final_memory = sys.getsizeof([])
        
        # Calculate memory difference
        memory_used = final_memory - initial_memory
        
        return memory_used, result
    
    def memory_intensive_function():
        """Function that uses a lot of memory."""
        return [i for i in range(100000)]
    
    def memory_efficient_function():
        """Function that uses memory efficiently."""
        return (i for i in range(100000))
    
    print("\nMemory Benchmarking:")
    print("-" * 25)
    
    # Test memory usage
    memory_used1, result1 = measure_memory_usage(memory_intensive_function)
    memory_used2, result2 = measure_memory_usage(memory_efficient_function)
    
    print(f"Memory intensive function: {memory_used1} bytes")
    print(f"Memory efficient function: {memory_used2} bytes")
    print(f"Memory savings: {memory_used1 - memory_used2} bytes")

# ============================================================================
# 6. ALGORITHM COMPLEXITY BENCHMARKING
# ============================================================================

def demonstrate_complexity_benchmarking():
    """Show how to benchmark different algorithm complexities."""
    
    def linear_search(arr: List[int], target: int) -> int:
        """O(n) linear search."""
        for i, num in enumerate(arr):
            if num == target:
                return i
        return -1
    
    def binary_search(arr: List[int], target: int) -> int:
        """O(log n) binary search (requires sorted array)."""
        left, right = 0, len(arr) - 1
        while left <= right:
            mid = (left + right) // 2
            if arr[mid] == target:
                return mid
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1
    
    print("\nAlgorithm Complexity Benchmarking:")
    print("-" * 40)
    
    # Test with different input sizes
    sizes = [1000, 10000, 100000]
    
    for size in sizes:
        # Create test data
        arr = list(range(size))
        target = size // 2
        
        print(f"\nInput size: {size}")
        
        # Benchmark linear search
        start_time = time.perf_counter()
        linear_search(arr, target)
        linear_time = time.perf_counter() - start_time
        
        # Benchmark binary search
        start_time = time.perf_counter()
        binary_search(arr, target)
        binary_time = time.perf_counter() - start_time
        
        print(f"  Linear search: {linear_time:.6f} seconds")
        print(f"  Binary search: {binary_time:.6f} seconds")
        print(f"  Speedup: {linear_time/binary_time:.2f}x")

# ============================================================================
# 7. EXERCISES
# ============================================================================

def exercises():
    """Practice exercises for benchmarking."""
    
    print("\n" + "="*50)
    print("BENCHMARKING EXERCISES")
    print("="*50)
    
    # Exercise 1: Benchmark sorting algorithms
    print("\nExercise 1: Sorting Algorithm Benchmark")
    # Compare bubble sort, merge sort, and built-in sort
    # Your code here:
    # def bubble_sort(arr):
    #     ...
    # def merge_sort(arr):
    #     ...
    # def benchmark_sorting():
    #     ...
    
    # Exercise 2: Data structure benchmarking
    print("\nExercise 2: Data Structure Benchmark")
    # Compare list, set, and dict for membership testing
    # Your code here:
    # def benchmark_data_structures():
    #     ...
    
    # Exercise 3: String operation benchmarking
    print("\nExercise 3: String Operation Benchmark")
    # Compare different string concatenation methods
    # Your code here:
    # def benchmark_string_operations():
    #     ...

# ============================================================================
# 8. MINI PROJECT: Performance Analyzer
# ============================================================================

class PerformanceAnalyzer:
    """A comprehensive performance analysis tool."""
    
    def __init__(self):
        self.benchmarks = {}
    
    def add_benchmark(self, name: str, func: Callable, *args, **kwargs):
        """Add a function to benchmark."""
        self.benchmarks[name] = {
            'function': func,
            'args': args,
            'kwargs': kwargs
        }
    
    def run_comprehensive_analysis(self, repetitions: int = 1000):
        """Run comprehensive performance analysis."""
        print("Comprehensive Performance Analysis")
        print("=" * 50)
        
        results = {}
        
        for name, data in self.benchmarks.items():
            print(f"\nAnalyzing {name}...")
            
            # Time analysis
            times = []
            for _ in range(repetitions):
                start_time = time.perf_counter()
                data['function'](*data['args'], **data['kwargs'])
                end_time = time.perf_counter()
                times.append(end_time - start_time)
            
            # Memory analysis
            gc.collect()
            initial_memory = sys.getsizeof([])
            result = data['function'](*data['args'], **data['kwargs'])
            final_memory = sys.getsizeof([])
            memory_used = final_memory - initial_memory
            
            # Calculate statistics
            mean_time = statistics.mean(times)
            std_time = statistics.stdev(times) if len(times) > 1 else 0
            min_time = min(times)
            max_time = max(times)
            
            results[name] = {
                'mean_time': mean_time,
                'std_time': std_time,
                'min_time': min_time,
                'max_time': max_time,
                'memory_used': memory_used,
                'result_size': sys.getsizeof(result) if hasattr(result, '__sizeof__') else 0
            }
        
        self._print_comprehensive_results(results)
        return results
    
    def _print_comprehensive_results(self, results: Dict[str, Any]):
        """Print comprehensive analysis results."""
        print("\n" + "=" * 80)
        print("COMPREHENSIVE PERFORMANCE ANALYSIS RESULTS")
        print("=" * 80)
        
        # Sort by mean time
        sorted_results = sorted(results.items(), key=lambda x: x[1]['mean_time'])
        
        print(f"{'Function':<20} {'Mean (s)':<10} {'Std (s)':<10} {'Memory (B)':<12} {'Speedup':<10}")
        print("-" * 80)
        
        fastest_time = sorted_results[0][1]['mean_time']
        
        for name, data in sorted_results:
            speedup = fastest_time / data['mean_time']
            print(f"{name:<20} {data['mean_time']:<10.6f} {data['std_time']:<10.6f} "
                  f"{data['memory_used']:<12} {speedup:<10.2f}x")

def test_performance_analyzer():
    """Test the PerformanceAnalyzer class."""
    print("\n" + "="*50)
    print("MINI PROJECT: Performance Analyzer")
    print("="*50)
    
    analyzer = PerformanceAnalyzer()
    
    # Add different implementations to test
    def inefficient_fibonacci(n):
        if n <= 1:
            return n
        return inefficient_fibonacci(n - 1) + inefficient_fibonacci(n - 2)
    
    def efficient_fibonacci(n):
        if n <= 1:
            return n
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b
    
    def list_append_method():
        result = []
        for i in range(10000):
            result.append(i)
        return result
    
    def list_comprehension_method():
        return [i for i in range(10000)]
    
    # Add benchmarks
    analyzer.add_benchmark("Inefficient Fibonacci", inefficient_fibonacci, 20)
    analyzer.add_benchmark("Efficient Fibonacci", efficient_fibonacci, 20)
    analyzer.add_benchmark("List Append", list_append_method)
    analyzer.add_benchmark("List Comprehension", list_comprehension_method)
    
    # Run analysis
    results = analyzer.run_comprehensive_analysis(repetitions=100)

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("Efficient Coding: Benchmarking and Performance Measurement")
    print("="*70)
    
    # Run demonstrations
    basic_benchmarking()
    demonstrate_timeit()
    demonstrate_memory_benchmarking()
    demonstrate_complexity_benchmarking()
    
    # Test benchmarking decorator
    @benchmark(repetitions=1000)
    def test_function():
        return sum(range(1000))
    
    test_function()
    
    # Test benchmark suite
    suite = BenchmarkSuite()
    suite.add_function("Sum with loop", lambda: sum(i for i in range(1000)))
    suite.add_function("Sum with range", lambda: sum(range(1000)))
    suite.run_benchmark(repetitions=1000)
    
    # Run exercises
    exercises()
    
    # Run mini project
    test_performance_analyzer()
    
    print("\n" + "="*50)
    print("Benchmarking module completed! Practice the exercises above.")
    print("="*50)
