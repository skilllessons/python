"""
PyTorch Fundamentals: Tensors Basics
===================================

This module covers PyTorch tensors, their creation, operations,
and fundamental properties. Tensors are the core data structure in PyTorch.
"""

import torch
import numpy as np
from typing import List, Tuple, Optional
import matplotlib.pyplot as plt

# ============================================================================
# 1. TENSOR CREATION
# ============================================================================

def demonstrate_tensor_creation():
    """Show different ways to create PyTorch tensors."""
    
    print("Tensor Creation Examples:")
    print("-" * 30)
    
    # From Python lists
    data = [1, 2, 3, 4, 5]
    tensor_from_list = torch.tensor(data)
    print(f"From list: {tensor_from_list}")
    print(f"Shape: {tensor_from_list.shape}, Type: {tensor_from_list.dtype}")
    
    # From NumPy arrays
    numpy_array = np.array([1, 2, 3, 4, 5])
    tensor_from_numpy = torch.from_numpy(numpy_array)
    print(f"\nFrom NumPy: {tensor_from_numpy}")
    
    # Zeros and ones
    zeros_tensor = torch.zeros(3, 4)
    ones_tensor = torch.ones(2, 3)
    print(f"\nZeros tensor:\n{zeros_tensor}")
    print(f"Ones tensor:\n{ones_tensor}")
    
    # Random tensors
    random_tensor = torch.rand(3, 3)
    normal_tensor = torch.randn(2, 4)  # Normal distribution
    print(f"\nRandom tensor:\n{random_tensor}")
    print(f"Normal tensor:\n{normal_tensor}")
    
    # Range tensors
    range_tensor = torch.arange(0, 10, 2)  # Start, end, step
    linspace_tensor = torch.linspace(0, 1, 5)  # Start, end, steps
    print(f"\nRange tensor: {range_tensor}")
    print(f"Linspace tensor: {linspace_tensor}")
    
    # Identity matrix
    identity = torch.eye(3)
    print(f"\nIdentity matrix:\n{identity}")

# ============================================================================
# 2. TENSOR PROPERTIES AND ATTRIBUTES
# ============================================================================

def demonstrate_tensor_properties():
    """Show tensor properties and attributes."""
    
    print("\nTensor Properties:")
    print("-" * 20)
    
    # Create a sample tensor
    tensor = torch.randn(2, 3, 4)
    print(f"Tensor:\n{tensor}")
    
    # Basic properties
    print(f"Shape: {tensor.shape}")
    print(f"Size: {tensor.size()}")
    print(f"Number of elements: {tensor.numel()}")
    print(f"Data type: {tensor.dtype}")
    print(f"Device: {tensor.device}")
    print(f"Requires gradient: {tensor.requires_grad}")
    
    # Dimension operations
    print(f"Number of dimensions: {tensor.ndim}")
    print(f"Dimension 0 size: {tensor.size(0)}")
    print(f"Dimension 1 size: {tensor.size(1)}")
    print(f"Dimension 2 size: {tensor.size(2)}")

# ============================================================================
# 3. TENSOR OPERATIONS
# ============================================================================

def demonstrate_tensor_operations():
    """Show basic tensor operations."""
    
    print("\nTensor Operations:")
    print("-" * 20)
    
    # Create sample tensors
    a = torch.tensor([1, 2, 3, 4])
    b = torch.tensor([5, 6, 7, 8])
    
    print(f"Tensor a: {a}")
    print(f"Tensor b: {b}")
    
    # Arithmetic operations
    print(f"\nAddition: {a + b}")
    print(f"Subtraction: {a - b}")
    print(f"Multiplication: {a * b}")
    print(f"Division: {a / b}")
    print(f"Power: {a ** 2}")
    
    # Matrix operations
    matrix_a = torch.randn(2, 3)
    matrix_b = torch.randn(3, 2)
    print(f"\nMatrix A:\n{matrix_a}")
    print(f"Matrix B:\n{matrix_b}")
    print(f"Matrix multiplication:\n{torch.mm(matrix_a, matrix_b)}")
    
    # Element-wise operations
    print(f"\nElement-wise max: {torch.max(a, b)}")
    print(f"Element-wise min: {torch.min(a, b)}")
    print(f"Absolute values: {torch.abs(torch.tensor([-1, -2, 3, -4]))}")
    print(f"Square root: {torch.sqrt(torch.tensor([1, 4, 9, 16]))}")

# ============================================================================
# 4. TENSOR INDEXING AND SLICING
# ============================================================================

def demonstrate_tensor_indexing():
    """Show tensor indexing and slicing operations."""
    
    print("\nTensor Indexing and Slicing:")
    print("-" * 30)
    
    # Create a 3D tensor
    tensor = torch.randn(3, 4, 5)
    print(f"Original tensor shape: {tensor.shape}")
    
    # Basic indexing
    print(f"First element: {tensor[0, 0, 0]}")
    print(f"First row: {tensor[0, 0, :]}")
    print(f"First column: {tensor[0, :, 0]}")
    
    # Slicing
    print(f"First 2 rows: {tensor[0, :2, :].shape}")
    print(f"Last 2 columns: {tensor[0, :, -2:].shape}")
    print(f"Every other element: {tensor[0, ::2, ::2].shape}")
    
    # Advanced indexing
    indices = torch.tensor([0, 2])
    selected = tensor[indices, :, :]
    print(f"Selected rows: {selected.shape}")
    
    # Boolean indexing
    mask = tensor > 0
    positive_values = tensor[mask]
    print(f"Positive values: {positive_values.shape}")

# ============================================================================
# 5. TENSOR RESHAPING AND DIMENSIONS
# ============================================================================

def demonstrate_tensor_reshaping():
    """Show tensor reshaping and dimension operations."""
    
    print("\nTensor Reshaping:")
    print("-" * 20)
    
    # Create a tensor
    original = torch.arange(24)
    print(f"Original tensor: {original}")
    print(f"Original shape: {original.shape}")
    
    # Reshape
    reshaped = original.reshape(2, 3, 4)
    print(f"Reshaped to (2, 3, 4):\n{reshaped}")
    
    # View (similar to reshape but shares memory)
    viewed = original.view(4, 6)
    print(f"Viewed as (4, 6):\n{viewed}")
    
    # Flatten
    flattened = reshaped.flatten()
    print(f"Flattened: {flattened}")
    
    # Squeeze and unsqueeze
    squeezed = reshaped.squeeze()  # Remove dimensions of size 1
    print(f"Squeezed shape: {squeezed.shape}")
    
    unsqueezed = original.unsqueeze(0)  # Add dimension at position 0
    print(f"Unsqueezed shape: {unsqueezed.shape}")
    
    # Transpose and permute
    transposed = reshaped.transpose(0, 1)
    print(f"Transposed shape: {transposed.shape}")
    
    permuted = reshaped.permute(2, 0, 1)
    print(f"Permuted shape: {permuted.shape}")

# ============================================================================
# 6. TENSOR CONCATENATION AND STACKING
# ============================================================================

def demonstrate_tensor_concatenation():
    """Show tensor concatenation and stacking operations."""
    
    print("\nTensor Concatenation and Stacking:")
    print("-" * 35)
    
    # Create sample tensors
    a = torch.tensor([1, 2, 3])
    b = torch.tensor([4, 5, 6])
    
    print(f"Tensor a: {a}")
    print(f"Tensor b: {b}")
    
    # Concatenation
    cat_dim0 = torch.cat([a, b], dim=0)
    print(f"Concatenated along dim 0: {cat_dim0}")
    
    # Stacking
    stacked = torch.stack([a, b], dim=0)
    print(f"Stacked along dim 0:\n{stacked}")
    
    # Multiple tensors
    c = torch.tensor([7, 8, 9])
    all_stacked = torch.stack([a, b, c], dim=0)
    print(f"All stacked:\n{all_stacked}")
    
    # Different dimensions
    matrix_a = torch.randn(2, 3)
    matrix_b = torch.randn(2, 3)
    matrix_c = torch.randn(2, 3)
    
    stacked_matrices = torch.stack([matrix_a, matrix_b, matrix_c], dim=0)
    print(f"Stacked matrices shape: {stacked_matrices.shape}")

# ============================================================================
# 7. TENSOR REDUCTION OPERATIONS
# ============================================================================

def demonstrate_tensor_reduction():
    """Show tensor reduction operations."""
    
    print("\nTensor Reduction Operations:")
    print("-" * 30)
    
    # Create a sample tensor
    tensor = torch.randn(3, 4)
    print(f"Original tensor:\n{tensor}")
    
    # Sum and mean
    total_sum = torch.sum(tensor)
    mean_value = torch.mean(tensor)
    print(f"Sum: {total_sum}")
    print(f"Mean: {mean_value}")
    
    # Sum along specific dimensions
    sum_dim0 = torch.sum(tensor, dim=0)
    sum_dim1 = torch.sum(tensor, dim=1)
    print(f"Sum along dim 0: {sum_dim0}")
    print(f"Sum along dim 1: {sum_dim1}")
    
    # Min and max
    min_value = torch.min(tensor)
    max_value = torch.max(tensor)
    min_indices = torch.argmin(tensor)
    max_indices = torch.argmax(tensor)
    
    print(f"Min value: {min_value}")
    print(f"Max value: {max_value}")
    print(f"Min indices: {min_indices}")
    print(f"Max indices: {max_indices}")
    
    # Statistical operations
    std_dev = torch.std(tensor)
    variance = torch.var(tensor)
    print(f"Standard deviation: {std_dev}")
    print(f"Variance: {variance}")

# ============================================================================
# 8. TENSOR COMPARISON AND LOGICAL OPERATIONS
# ============================================================================

def demonstrate_tensor_comparison():
    """Show tensor comparison and logical operations."""
    
    print("\nTensor Comparison and Logical Operations:")
    print("-" * 45)
    
    # Create sample tensors
    a = torch.tensor([1, 2, 3, 4, 5])
    b = torch.tensor([1, 3, 3, 4, 6])
    
    print(f"Tensor a: {a}")
    print(f"Tensor b: {b}")
    
    # Comparison operations
    equal = a == b
    not_equal = a != b
    greater = a > b
    less_equal = a <= b
    
    print(f"Equal: {equal}")
    print(f"Not equal: {not_equal}")
    print(f"Greater than: {greater}")
    print(f"Less than or equal: {less_equal}")
    
    # Logical operations
    logical_and = torch.logical_and(a > 2, b < 5)
    logical_or = torch.logical_or(a > 3, b < 3)
    logical_not = torch.logical_not(a > 3)
    
    print(f"Logical AND (a > 2 and b < 5): {logical_and}")
    print(f"Logical OR (a > 3 or b < 3): {logical_or}")
    print(f"Logical NOT (not a > 3): {logical_not}")
    
    # Any and all
    any_true = torch.any(a > 3)
    all_true = torch.all(a > 0)
    print(f"Any a > 3: {any_true}")
    print(f"All a > 0: {all_true}")

# ============================================================================
# 9. EXERCISES
# ============================================================================

def exercises():
    """Practice exercises for PyTorch tensors."""
    
    print("\n" + "="*50)
    print("PYTORCH TENSOR EXERCISES")
    print("="*50)
    
    # Exercise 1: Create a tensor and perform operations
    print("\nExercise 1: Basic Tensor Operations")
    # Create a 3x3 tensor with random values and perform various operations
    # Your code here:
    # tensor = ...
    # result = ...
    
    # Exercise 2: Tensor reshaping challenge
    print("\nExercise 2: Tensor Reshaping")
    # Create a tensor of shape (2, 3, 4) and reshape it to (6, 4)
    # Your code here:
    # original = ...
    # reshaped = ...
    
    # Exercise 3: Tensor operations
    print("\nExercise 3: Advanced Tensor Operations")
    # Create two tensors and perform matrix multiplication, element-wise operations
    # Your code here:
    # a = ...
    # b = ...
    # result = ...

# ============================================================================
# 10. MINI PROJECT: Tensor Calculator
# ============================================================================

class TensorCalculator:
    """A simple calculator that works with PyTorch tensors."""
    
    def __init__(self):
        self.history = []
    
    def add(self, a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
        """Add two tensors."""
        result = a + b
        self.history.append(f"Addition: {a} + {b} = {result}")
        return result
    
    def multiply(self, a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
        """Multiply two tensors."""
        result = a * b
        self.history.append(f"Multiplication: {a} * {b} = {result}")
        return result
    
    def matrix_multiply(self, a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
        """Matrix multiplication of two tensors."""
        result = torch.mm(a, b)
        self.history.append(f"Matrix multiplication: {a.shape} @ {b.shape} = {result.shape}")
        return result
    
    def reduce_sum(self, tensor: torch.Tensor, dim: Optional[int] = None) -> torch.Tensor:
        """Sum reduction of a tensor."""
        result = torch.sum(tensor, dim=dim)
        self.history.append(f"Sum reduction: {tensor.shape} -> {result.shape}")
        return result
    
    def get_history(self) -> List[str]:
        """Get calculation history."""
        return self.history.copy()

def test_tensor_calculator():
    """Test the TensorCalculator class."""
    print("\n" + "="*50)
    print("MINI PROJECT: Tensor Calculator")
    print("="*50)
    
    calc = TensorCalculator()
    
    # Test basic operations
    a = torch.tensor([1, 2, 3])
    b = torch.tensor([4, 5, 6])
    
    result1 = calc.add(a, b)
    result2 = calc.multiply(a, b)
    
    print(f"Addition result: {result1}")
    print(f"Multiplication result: {result2}")
    
    # Test matrix operations
    matrix_a = torch.randn(2, 3)
    matrix_b = torch.randn(3, 2)
    
    result3 = calc.matrix_multiply(matrix_a, matrix_b)
    result4 = calc.reduce_sum(matrix_a, dim=0)
    
    print(f"Matrix multiplication result shape: {result3.shape}")
    print(f"Sum reduction result: {result4}")
    
    # Show history
    print("\nCalculation History:")
    for i, operation in enumerate(calc.get_history(), 1):
        print(f"  {i}. {operation}")

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("PyTorch Fundamentals: Tensors Basics")
    print("="*50)
    
    # Run demonstrations
    demonstrate_tensor_creation()
    demonstrate_tensor_properties()
    demonstrate_tensor_operations()
    demonstrate_tensor_indexing()
    demonstrate_tensor_reshaping()
    demonstrate_tensor_concatenation()
    demonstrate_tensor_reduction()
    demonstrate_tensor_comparison()
    
    # Run exercises
    exercises()
    
    # Run mini project
    test_tensor_calculator()
    
    print("\n" + "="*50)
    print("PyTorch tensors module completed! Practice the exercises above.")
    print("="*50)
