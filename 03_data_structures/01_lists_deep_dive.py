"""
Advanced Data Structures: Lists Deep Dive
========================================

This module explores Python lists in depth, including advanced operations,
performance characteristics, and optimization techniques.
"""

import time
import sys
from typing import List, Any, Optional, Tuple
from collections import deque

# ============================================================================
# 1. LIST FUNDAMENTALS AND CHARACTERISTICS
# ============================================================================

def demonstrate_list_characteristics():
    """Show the fundamental characteristics of Python lists."""
    
    # Lists are dynamic arrays
    print("List Characteristics:")
    print("-" * 30)
    
    # Dynamic sizing
    my_list = []
    print(f"Empty list size: {sys.getsizeof(my_list)} bytes")
    
    for i in range(10):
        my_list.append(i)
        print(f"List with {len(my_list)} items: {sys.getsizeof(my_list)} bytes")
    
    # Heterogeneous data
    mixed_list = [1, "hello", 3.14, [1, 2, 3], {"key": "value"}]
    print(f"\nMixed data types: {mixed_list}")
    
    # Mutable
    original = [1, 2, 3]
    modified = original
    modified[0] = 99
    print(f"Original: {original}, Modified: {modified}")
    print(f"Same object: {original is modified}")

# ============================================================================
# 2. LIST OPERATIONS AND COMPLEXITY
# ============================================================================

def demonstrate_list_operations():
    """Show different list operations and their complexity."""
    
    print("\nList Operations and Complexity:")
    print("-" * 40)
    
    # O(1) operations
    my_list = [1, 2, 3, 4, 5]
    print(f"Original list: {my_list}")
    
    # Access by index - O(1)
    print(f"Access by index [2]: {my_list[2]}")
    
    # Append - O(1) amortized
    my_list.append(6)
    print(f"After append: {my_list}")
    
    # Pop from end - O(1)
    popped = my_list.pop()
    print(f"Popped: {popped}, List: {my_list}")
    
    # O(n) operations
    # Insert at beginning - O(n)
    my_list.insert(0, 0)
    print(f"After insert(0, 0): {my_list}")
    
    # Delete from beginning - O(n)
    del my_list[0]
    print(f"After del my_list[0]: {my_list}")
    
    # Search - O(n)
    try:
        index = my_list.index(3)
        print(f"Index of 3: {index}")
    except ValueError:
        print("3 not found")

# ============================================================================
# 3. LIST SLICING AND ADVANCED INDEXING
# ============================================================================

def demonstrate_advanced_slicing():
    """Show advanced slicing techniques."""
    
    print("\nAdvanced Slicing:")
    print("-" * 20)
    
    numbers = list(range(10))
    print(f"Original: {numbers}")
    
    # Basic slicing: list[start:stop:step]
    print(f"numbers[2:7]: {numbers[2:7]}")
    print(f"numbers[:5]: {numbers[:5]}")
    print(f"numbers[5:]: {numbers[5:]}")
    print(f"numbers[::2]: {numbers[::2]}")  # Every second element
    print(f"numbers[::-1]: {numbers[::-1]}")  # Reverse
    
    # Negative indexing
    print(f"numbers[-3:]: {numbers[-3:]}")  # Last 3 elements
    print(f"numbers[:-3]: {numbers[:-3]}")  # All except last 3
    print(f"numbers[-1]: {numbers[-1]}")    # Last element
    
    # Slicing with step
    print(f"numbers[1:8:2]: {numbers[1:8:2]}")  # From index 1 to 8, step 2
    print(f"numbers[8:1:-2]: {numbers[8:1:-2]}")  # Reverse with step 2

# ============================================================================
# 4. LIST COMPREHENSIONS AND GENERATOR EXPRESSIONS
# ============================================================================

def demonstrate_list_comprehensions():
    """Show list comprehensions and their performance."""
    
    print("\nList Comprehensions:")
    print("-" * 25)
    
    # Basic list comprehension
    squares = [x**2 for x in range(10)]
    print(f"Squares: {squares}")
    
    # List comprehension with condition
    even_squares = [x**2 for x in range(10) if x % 2 == 0]
    print(f"Even squares: {even_squares}")
    
    # Nested list comprehension
    matrix = [[i + j for j in range(3)] for i in range(3)]
    print(f"3x3 matrix: {matrix}")
    
    # Generator expression (memory efficient)
    large_squares = (x**2 for x in range(1000000))
    print(f"Generator object: {large_squares}")
    print(f"First few values: {[next(large_squares) for _ in range(5)]}")

# ============================================================================
# 5. PERFORMANCE COMPARISONS
# ============================================================================

def performance_comparisons():
    """Compare performance of different list operations."""
    
    print("\nPerformance Comparisons:")
    print("-" * 25)
    
    # Compare append vs insert
    def test_append(n: int) -> float:
        start_time = time.time()
        lst = []
        for i in range(n):
            lst.append(i)
        return time.time() - start_time
    
    def test_insert(n: int) -> float:
        start_time = time.time()
        lst = []
        for i in range(n):
            lst.insert(0, i)  # Insert at beginning
        return time.time() - start_time
    
    n = 10000
    append_time = test_append(n)
    insert_time = test_insert(n)
    
    print(f"Append {n} items: {append_time:.4f} seconds")
    print(f"Insert {n} items at beginning: {insert_time:.4f} seconds")
    print(f"Speedup factor: {insert_time/append_time:.1f}x")

# ============================================================================
# 6. LIST OPTIMIZATION TECHNIQUES
# ============================================================================

def demonstrate_optimization_techniques():
    """Show techniques for optimizing list operations."""
    
    print("\nList Optimization Techniques:")
    print("-" * 30)
    
    # Pre-allocate list size
    def inefficient_growth():
        lst = []
        for i in range(10000):
            lst.append(i)
        return lst
    
    def efficient_preallocation():
        lst = [0] * 10000  # Pre-allocate
        for i in range(10000):
            lst[i] = i
        return lst
    
    # Time comparison
    start = time.time()
    inefficient_growth()
    inefficient_time = time.time() - start
    
    start = time.time()
    efficient_preallocation()
    efficient_time = time.time() - start
    
    print(f"Inefficient growth: {inefficient_time:.4f} seconds")
    print(f"Efficient preallocation: {efficient_time:.4f} seconds")
    print(f"Speedup: {inefficient_time/efficient_time:.1f}x")
    
    # Use deque for frequent insertions/deletions at ends
    print(f"\nDeque vs List for frequent operations:")
    
    def test_list_operations(n: int) -> float:
        start = time.time()
        lst = []
        for i in range(n):
            lst.insert(0, i)  # Insert at beginning
        return time.time() - start
    
    def test_deque_operations(n: int) -> float:
        start = time.time()
        dq = deque()
        for i in range(n):
            dq.appendleft(i)  # Insert at beginning
        return time.time() - start
    
    n = 10000
    list_time = test_list_operations(n)
    deque_time = test_deque_operations(n)
    
    print(f"List insert at beginning: {list_time:.4f} seconds")
    print(f"Deque appendleft: {deque_time:.4f} seconds")
    print(f"Deque speedup: {list_time/deque_time:.1f}x")

# ============================================================================
# 7. COMMON LIST PATTERNS AND IDIOMS
# ============================================================================

def demonstrate_list_patterns():
    """Show common list patterns and Python idioms."""
    
    print("\nCommon List Patterns:")
    print("-" * 20)
    
    # Flattening nested lists
    nested = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    flattened = [item for sublist in nested for item in sublist]
    print(f"Nested: {nested}")
    print(f"Flattened: {flattened}")
    
    # Removing duplicates while preserving order
    duplicates = [1, 2, 2, 3, 4, 4, 5]
    unique = list(dict.fromkeys(duplicates))  # Python 3.7+
    print(f"With duplicates: {duplicates}")
    print(f"Unique (preserving order): {unique}")
    
    # Transposing a matrix
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    transposed = list(zip(*matrix))
    print(f"Original matrix: {matrix}")
    print(f"Transposed: {transposed}")
    
    # Chunking a list
    def chunk_list(lst: List[Any], chunk_size: int) -> List[List[Any]]:
        return [lst[i:i + chunk_size] for i in range(0, len(lst), chunk_size)]
    
    numbers = list(range(10))
    chunks = chunk_list(numbers, 3)
    print(f"Original: {numbers}")
    print(f"Chunked (size 3): {chunks}")

# ============================================================================
# 8. EXERCISES
# ============================================================================

def exercises():
    """Practice exercises for lists."""
    
    print("\n" + "="*50)
    print("LIST EXERCISES")
    print("="*50)
    
    # Exercise 1: Implement a sliding window
    print("\nExercise 1: Sliding Window")
    # Create a function that returns all subarrays of size k
    # Your code here:
    # def sliding_window(arr, k):
    #     ...
    
    # Exercise 2: Find the longest increasing subsequence
    print("\nExercise 2: Longest Increasing Subsequence")
    # Find the length of the longest increasing subsequence
    # Your code here:
    # def longest_increasing_subsequence(arr):
    #     ...
    
    # Exercise 3: Implement a circular buffer
    print("\nExercise 3: Circular Buffer")
    # Implement a circular buffer using a list
    # Your code here:
    # class CircularBuffer:
    #     ...

# ============================================================================
# 9. MINI PROJECT: Custom List Implementation
# ============================================================================

class CustomList:
    """A custom list implementation with some additional features."""
    
    def __init__(self, initial_data: Optional[List[Any]] = None):
        """Initialize the custom list."""
        self._data = initial_data.copy() if initial_data else []
        self._size = len(self._data)
    
    def append(self, item: Any) -> None:
        """Add an item to the end of the list."""
        self._data.append(item)
        self._size += 1
    
    def insert(self, index: int, item: Any) -> None:
        """Insert an item at a specific index."""
        self._data.insert(index, item)
        self._size += 1
    
    def remove(self, item: Any) -> None:
        """Remove the first occurrence of an item."""
        self._data.remove(item)
        self._size -= 1
    
    def pop(self, index: int = -1) -> Any:
        """Remove and return the item at the specified index."""
        item = self._data.pop(index)
        self._size -= 1
        return item
    
    def __getitem__(self, index: int) -> Any:
        """Get item at index."""
        return self._data[index]
    
    def __setitem__(self, index: int, value: Any) -> None:
        """Set item at index."""
        self._data[index] = value
    
    def __len__(self) -> int:
        """Return the length of the list."""
        return self._size
    
    def __str__(self) -> str:
        """String representation."""
        return str(self._data)
    
    def reverse(self) -> None:
        """Reverse the list in place."""
        self._data.reverse()
    
    def sort(self, reverse: bool = False) -> None:
        """Sort the list in place."""
        self._data.sort(reverse=reverse)
    
    def count(self, item: Any) -> int:
        """Count occurrences of an item."""
        return self._data.count(item)
    
    def index(self, item: Any) -> int:
        """Find the index of the first occurrence of an item."""
        return self._data.index(item)

def test_custom_list():
    """Test the CustomList implementation."""
    print("\n" + "="*50)
    print("MINI PROJECT: Custom List Implementation")
    print("="*50)
    
    # Create a custom list
    clist = CustomList([1, 2, 3, 4, 5])
    print(f"Original: {clist}")
    
    # Test operations
    clist.append(6)
    print(f"After append(6): {clist}")
    
    clist.insert(0, 0)
    print(f"After insert(0, 0): {clist}")
    
    clist.remove(3)
    print(f"After remove(3): {clist}")
    
    popped = clist.pop()
    print(f"Popped: {popped}, List: {clist}")
    
    clist.reverse()
    print(f"After reverse: {clist}")
    
    clist.sort()
    print(f"After sort: {clist}")
    
    print(f"Count of 2: {clist.count(2)}")
    print(f"Index of 4: {clist.index(4)}")

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("Advanced Data Structures: Lists Deep Dive")
    print("="*50)
    
    # Run demonstrations
    demonstrate_list_characteristics()
    demonstrate_list_operations()
    demonstrate_advanced_slicing()
    demonstrate_list_comprehensions()
    performance_comparisons()
    demonstrate_optimization_techniques()
    demonstrate_list_patterns()
    
    # Run exercises
    exercises()
    
    # Run mini project
    test_custom_list()
    
    print("\n" + "="*50)
    print("Lists deep dive completed! Practice the exercises above.")
    print("="*50)
