"""
PyTorch Fundamentals: Automatic Differentiation and Gradients
===========================================================

This module covers PyTorch's autograd system, which provides automatic
differentiation for building and training neural networks.
"""

import torch
import torch.nn as nn
import numpy as np
from typing import List, Tuple, Optional
import matplotlib.pyplot as plt

# ============================================================================
# 1. BASIC AUTOMATIC DIFFERENTIATION
# ============================================================================

def demonstrate_basic_autograd():
    """Show basic automatic differentiation concepts."""
    
    print("Basic Automatic Differentiation:")
    print("-" * 35)
    
    # Create a tensor with requires_grad=True
    x = torch.tensor(2.0, requires_grad=True)
    print(f"x = {x}")
    print(f"x.requires_grad = {x.requires_grad}")
    
    # Define a simple function: y = x^2 + 3x + 1
    y = x**2 + 3*x + 1
    print(f"y = x^2 + 3x + 1 = {y}")
    
    # Compute gradients
    y.backward()
    print(f"dy/dx = 2x + 3 = {x.grad}")
    
    # Verify manually: dy/dx = 2x + 3 = 2(2) + 3 = 7
    manual_gradient = 2 * 2 + 3
    print(f"Manual calculation: dy/dx = {manual_gradient}")
    print(f"Gradients match: {abs(x.grad - manual_gradient) < 1e-6}")

# ============================================================================
# 2. MULTIPLE VARIABLES AND PARTIAL DERIVATIVES
# ============================================================================

def demonstrate_multiple_variables():
    """Show automatic differentiation with multiple variables."""
    
    print("\nMultiple Variables and Partial Derivatives:")
    print("-" * 45)
    
    # Create tensors with requires_grad=True
    x = torch.tensor(3.0, requires_grad=True)
    y = torch.tensor(4.0, requires_grad=True)
    
    print(f"x = {x}, y = {y}")
    
    # Define a function: z = x^2 + y^2
    z = x**2 + y**2
    print(f"z = x^2 + y^2 = {z}")
    
    # Compute gradients
    z.backward()
    print(f"∂z/∂x = 2x = {x.grad}")
    print(f"∂z/∂y = 2y = {y.grad}")
    
    # Verify manually
    print(f"Manual ∂z/∂x = 2(3) = 6")
    print(f"Manual ∂z/∂y = 2(4) = 8")

# ============================================================================
# 3. COMPLEX FUNCTIONS AND CHAIN RULE
# ============================================================================

def demonstrate_chain_rule():
    """Show how autograd handles the chain rule."""
    
    print("\nChain Rule and Complex Functions:")
    print("-" * 35)
    
    # Create input tensor
    x = torch.tensor(2.0, requires_grad=True)
    
    # Define a complex function: y = sin(x^2 + 3x)
    y = torch.sin(x**2 + 3*x)
    print(f"y = sin(x^2 + 3x) = {y}")
    
    # Compute gradients
    y.backward()
    print(f"dy/dx = cos(x^2 + 3x) * (2x + 3) = {x.grad}")
    
    # Verify manually
    # Let u = x^2 + 3x, then y = sin(u)
    # dy/dx = cos(u) * du/dx = cos(u) * (2x + 3)
    u = 2**2 + 3*2  # u = 10
    manual_gradient = torch.cos(torch.tensor(u)) * (2*2 + 3)  # cos(10) * 7
    print(f"Manual calculation: dy/dx = {manual_gradient}")
    print(f"Gradients match: {abs(x.grad - manual_gradient) < 1e-6}")

# ============================================================================
# 4. VECTOR-VALUED FUNCTIONS AND JACOBIANS
# ============================================================================

def demonstrate_vector_functions():
    """Show automatic differentiation with vector-valued functions."""
    
    print("\nVector-Valued Functions:")
    print("-" * 30)
    
    # Create input tensor
    x = torch.tensor([1.0, 2.0, 3.0], requires_grad=True)
    print(f"x = {x}")
    
    # Define vector-valued function: y = [x^2, x^3, sin(x)]
    y1 = x**2
    y2 = x**3
    y3 = torch.sin(x)
    
    # Stack into a vector
    y = torch.stack([y1, y2, y3])
    print(f"y = [x^2, x^3, sin(x)] = {y}")
    
    # Compute gradients for each output
    gradients = []
    for i in range(len(y)):
        # Zero out previous gradients
        x.grad.zero_() if x.grad is not None else None
        
        # Compute gradient for this output
        y[i].backward(retain_graph=True)
        gradients.append(x.grad.clone())
    
    # Stack gradients to form Jacobian
    jacobian = torch.stack(gradients)
    print(f"Jacobian matrix:\n{jacobian}")

# ============================================================================
# 5. GRADIENT ACCUMULATION AND ZEROING
# ============================================================================

def demonstrate_gradient_accumulation():
    """Show gradient accumulation and zeroing."""
    
    print("\nGradient Accumulation and Zeroing:")
    print("-" * 40)
    
    # Create tensor
    x = torch.tensor(2.0, requires_grad=True)
    
    # Multiple backward passes without zeroing
    print("Without zeroing gradients:")
    for i in range(3):
        y = x**2
        y.backward()
        print(f"Step {i+1}: gradient = {x.grad}")
    
    # Zero gradients
    x.grad.zero_()
    print(f"After zeroing: gradient = {x.grad}")
    
    # Multiple backward passes with zeroing
    print("\nWith zeroing gradients:")
    for i in range(3):
        y = x**2
        y.backward()
        print(f"Step {i+1}: gradient = {x.grad}")
        x.grad.zero_()

# ============================================================================
# 6. DETACHING TENSORS
# ============================================================================

def demonstrate_detaching():
    """Show how to detach tensors from the computation graph."""
    
    print("\nDetaching Tensors:")
    print("-" * 20)
    
    # Create tensor with gradient tracking
    x = torch.tensor(3.0, requires_grad=True)
    y = x**2
    
    print(f"x = {x}, requires_grad = {x.requires_grad}")
    print(f"y = {y}, requires_grad = {y.requires_grad}")
    
    # Detach y from computation graph
    y_detached = y.detach()
    print(f"y_detached = {y_detached}, requires_grad = {y_detached.requires_grad}")
    
    # Try to compute gradients on detached tensor
    try:
        y_detached.backward()
        print("This should not print")
    except RuntimeError as e:
        print(f"Error (expected): {e}")
    
    # Original y still has gradient tracking
    y.backward()
    print(f"Gradient of x: {x.grad}")

# ============================================================================
# 7. GRADIENT CLIPPING
# ============================================================================

def demonstrate_gradient_clipping():
    """Show gradient clipping techniques."""
    
    print("\nGradient Clipping:")
    print("-" * 20)
    
    # Create a model with large gradients
    model = nn.Linear(10, 1)
    optimizer = torch.optim.SGD(model.parameters(), lr=0.01)
    
    # Generate some data
    x = torch.randn(100, 10)
    y = torch.randn(100, 1)
    
    # Forward pass
    output = model(x)
    loss = nn.MSELoss()(output, y)
    
    # Backward pass
    loss.backward()
    
    # Check gradients before clipping
    total_norm_before = torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
    print(f"Total gradient norm before clipping: {total_norm_before}")
    
    # Clip gradients
    torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
    
    # Check gradients after clipping
    total_norm_after = torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
    print(f"Total gradient norm after clipping: {total_norm_after}")

# ============================================================================
# 8. CUSTOM GRADIENT FUNCTIONS
# ============================================================================

def demonstrate_custom_gradients():
    """Show how to define custom gradient functions."""
    
    print("\nCustom Gradient Functions:")
    print("-" * 30)
    
    class CustomFunction(torch.autograd.Function):
        """Custom function with defined forward and backward passes."""
        
        @staticmethod
        def forward(ctx, x):
            """Forward pass: y = x^3."""
            ctx.save_for_backward(x)
            return x**3
        
        @staticmethod
        def backward(ctx, grad_output):
            """Backward pass: dy/dx = 3x^2."""
            x, = ctx.saved_tensors
            return grad_output * 3 * x**2
    
    # Use the custom function
    x = torch.tensor(2.0, requires_grad=True)
    y = CustomFunction.apply(x)
    
    print(f"x = {x}")
    print(f"y = x^3 = {y}")
    
    # Compute gradients
    y.backward()
    print(f"dy/dx = 3x^2 = {x.grad}")
    
    # Verify manually
    manual_gradient = 3 * 2**2
    print(f"Manual calculation: dy/dx = {manual_gradient}")
    print(f"Gradients match: {abs(x.grad - manual_gradient) < 1e-6}")

# ============================================================================
# 9. GRADIENT CHECKING
# ============================================================================

def demonstrate_gradient_checking():
    """Show how to check gradients numerically."""
    
    print("\nGradient Checking:")
    print("-" * 20)
    
    def numerical_gradient(f, x, epsilon=1e-7):
        """Compute numerical gradient using finite differences."""
        grad = torch.zeros_like(x)
        for i in range(x.numel()):
            x_plus = x.clone()
            x_minus = x.clone()
            x_plus.flatten()[i] += epsilon
            x_minus.flatten()[i] -= epsilon
            
            grad.flatten()[i] = (f(x_plus) - f(x_minus)) / (2 * epsilon)
        return grad
    
    # Define function
    def f(x):
        return torch.sum(x**2 + torch.sin(x))
    
    # Create input
    x = torch.randn(3, requires_grad=True)
    
    # Compute analytical gradient
    y = f(x)
    y.backward()
    analytical_grad = x.grad.clone()
    
    # Compute numerical gradient
    numerical_grad = numerical_gradient(f, x)
    
    print(f"Analytical gradient: {analytical_grad}")
    print(f"Numerical gradient: {numerical_grad}")
    print(f"Difference: {torch.abs(analytical_grad - numerical_grad).max()}")
    print(f"Gradients match: {torch.abs(analytical_grad - numerical_grad).max() < 1e-5}")

# ============================================================================
# 10. EXERCISES
# ============================================================================

def exercises():
    """Practice exercises for autograd and gradients."""
    
    print("\n" + "="*50)
    print("AUTOGRAD EXERCISES")
    print("="*50)
    
    # Exercise 1: Compute gradients for complex function
    print("\nExercise 1: Complex Function Gradients")
    # Compute gradients for f(x) = exp(sin(x^2))
    # Your code here:
    # x = torch.tensor(1.0, requires_grad=True)
    # y = ...
    # y.backward()
    # print(f"Gradient: {x.grad}")
    
    # Exercise 2: Vector gradients
    print("\nExercise 2: Vector Gradients")
    # Compute gradients for f(x, y) = [x^2 + y^2, x*y]
    # Your code here:
    # x = torch.tensor(2.0, requires_grad=True)
    # y = torch.tensor(3.0, requires_grad=True)
    # ...
    
    # Exercise 3: Custom gradient function
    print("\nExercise 3: Custom Gradient Function")
    # Create a custom function for f(x) = |x|
    # Your code here:
    # class AbsFunction(torch.autograd.Function):
    #     ...

# ============================================================================
# 11. MINI PROJECT: Simple Neural Network Training
# ============================================================================

class SimpleNN(nn.Module):
    """A simple neural network for demonstration."""
    
    def __init__(self, input_size: int, hidden_size: int, output_size: int):
        super().__init__()
        self.layer1 = nn.Linear(input_size, hidden_size)
        self.layer2 = nn.Linear(hidden_size, output_size)
        self.activation = nn.ReLU()
    
    def forward(self, x):
        x = self.activation(self.layer1(x))
        x = self.layer2(x)
        return x

def train_simple_network():
    """Train a simple neural network using autograd."""
    
    print("\n" + "="*50)
    print("MINI PROJECT: Simple Neural Network Training")
    print("="*50)
    
    # Create model
    model = SimpleNN(input_size=2, hidden_size=10, output_size=1)
    optimizer = torch.optim.SGD(model.parameters(), lr=0.01)
    criterion = nn.MSELoss()
    
    # Generate synthetic data: y = 2*x1 + 3*x2 + noise
    torch.manual_seed(42)
    x = torch.randn(100, 2)
    y_true = 2*x[:, 0] + 3*x[:, 1] + 0.1*torch.randn(100)
    
    print("Training neural network...")
    losses = []
    
    for epoch in range(100):
        # Forward pass
        y_pred = model(x).squeeze()
        loss = criterion(y_pred, y_true)
        
        # Backward pass
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        
        if epoch % 20 == 0:
            print(f"Epoch {epoch}, Loss: {loss.item():.4f}")
            losses.append(loss.item())
    
    print(f"Final loss: {loss.item():.4f}")
    
    # Test the model
    with torch.no_grad():
        test_x = torch.tensor([[1.0, 2.0], [3.0, 4.0]])
        test_y_pred = model(test_x).squeeze()
        test_y_true = 2*test_x[:, 0] + 3*test_x[:, 1]
        
        print(f"\nTest predictions:")
        print(f"Input: {test_x}")
        print(f"Predicted: {test_y_pred}")
        print(f"Expected: {test_y_true}")
    
    return model, losses

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("PyTorch Fundamentals: Automatic Differentiation and Gradients")
    print("="*70)
    
    # Run demonstrations
    demonstrate_basic_autograd()
    demonstrate_multiple_variables()
    demonstrate_chain_rule()
    demonstrate_vector_functions()
    demonstrate_gradient_accumulation()
    demonstrate_detaching()
    demonstrate_gradient_clipping()
    demonstrate_custom_gradients()
    demonstrate_gradient_checking()
    
    # Run exercises
    exercises()
    
    # Run mini project
    model, losses = train_simple_network()
    
    print("\n" + "="*50)
    print("Autograd module completed! Practice the exercises above.")
    print("="*50)
