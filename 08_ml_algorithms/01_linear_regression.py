"""
Machine Learning Algorithms: Linear Regression from Scratch
==========================================================

This module implements linear regression from scratch, including
gradient descent optimization and various evaluation metrics.
"""

import numpy as np
import matplotlib.pyplot as plt
from typing import Tuple, List, Optional
import time

# ============================================================================
# 1. LINEAR REGRESSION IMPLEMENTATION
# ============================================================================

class LinearRegression:
    """Linear regression implementation from scratch."""
    
    def __init__(self, learning_rate: float = 0.01, max_iterations: int = 1000):
        """
        Initialize linear regression model.
        
        Args:
            learning_rate: Step size for gradient descent
            max_iterations: Maximum number of training iterations
        """
        self.learning_rate = learning_rate
        self.max_iterations = max_iterations
        self.weights = None
        self.bias = None
        self.cost_history = []
    
    def _initialize_parameters(self, n_features: int) -> None:
        """Initialize weights and bias."""
        self.weights = np.random.randn(n_features) * 0.01
        self.bias = 0.0
    
    def _compute_predictions(self, X: np.ndarray) -> np.ndarray:
        """Compute predictions: y = X * weights + bias."""
        return np.dot(X, self.weights) + self.bias
    
    def _compute_cost(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Compute mean squared error cost."""
        m = len(y_true)
        return np.sum((y_true - y_pred) ** 2) / (2 * m)
    
    def _compute_gradients(self, X: np.ndarray, y_true: np.ndarray, y_pred: np.ndarray) -> Tuple[np.ndarray, float]:
        """Compute gradients for weights and bias."""
        m = len(y_true)
        
        # Gradient for weights: dJ/dw = (1/m) * X^T * (y_pred - y_true)
        dw = np.dot(X.T, (y_pred - y_true)) / m
        
        # Gradient for bias: dJ/db = (1/m) * sum(y_pred - y_true)
        db = np.sum(y_pred - y_true) / m
        
        return dw, db
    
    def fit(self, X: np.ndarray, y: np.ndarray, verbose: bool = False) -> 'LinearRegression':
        """
        Train the linear regression model using gradient descent.
        
        Args:
            X: Training features (n_samples, n_features)
            y: Target values (n_samples,)
            verbose: Whether to print training progress
        
        Returns:
            self: Trained model
        """
        # Ensure X is 2D
        if X.ndim == 1:
            X = X.reshape(-1, 1)
        
        n_samples, n_features = X.shape
        
        # Initialize parameters
        self._initialize_parameters(n_features)
        
        # Gradient descent
        for iteration in range(self.max_iterations):
            # Forward pass
            y_pred = self._compute_predictions(X)
            
            # Compute cost
            cost = self._compute_cost(y, y_pred)
            self.cost_history.append(cost)
            
            # Compute gradients
            dw, db = self._compute_gradients(X, y, y_pred)
            
            # Update parameters
            self.weights -= self.learning_rate * dw
            self.bias -= self.learning_rate * db
            
            # Print progress
            if verbose and iteration % 100 == 0:
                print(f"Iteration {iteration}: Cost = {cost:.6f}")
        
        return self
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """
        Make predictions using the trained model.
        
        Args:
            X: Input features (n_samples, n_features)
        
        Returns:
            Predictions (n_samples,)
        """
        if self.weights is None:
            raise ValueError("Model must be trained before making predictions")
        
        if X.ndim == 1:
            X = X.reshape(-1, 1)
        
        return self._compute_predictions(X)
    
    def get_parameters(self) -> Tuple[np.ndarray, float]:
        """Get the learned parameters."""
        return self.weights, self.bias

# ============================================================================
# 2. EVALUATION METRICS
# ============================================================================

def mean_squared_error(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Compute mean squared error."""
    return np.mean((y_true - y_pred) ** 2)

def root_mean_squared_error(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Compute root mean squared error."""
    return np.sqrt(mean_squared_error(y_true, y_pred))

def mean_absolute_error(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Compute mean absolute error."""
    return np.mean(np.abs(y_true - y_pred))

def r_squared_score(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Compute R-squared score (coefficient of determination)."""
    ss_res = np.sum((y_true - y_pred) ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
    return 1 - (ss_res / ss_tot)

def evaluate_model(y_true: np.ndarray, y_pred: np.ndarray) -> dict:
    """Evaluate model performance using multiple metrics."""
    return {
        'mse': mean_squared_error(y_true, y_pred),
        'rmse': root_mean_squared_error(y_true, y_pred),
        'mae': mean_absolute_error(y_true, y_pred),
        'r2': r_squared_score(y_true, y_pred)
    }

# ============================================================================
# 3. DATA GENERATION AND VISUALIZATION
# ============================================================================

def generate_linear_data(n_samples: int = 100, noise: float = 0.1, 
                        true_weights: Optional[np.ndarray] = None,
                        true_bias: float = 2.0) -> Tuple[np.ndarray, np.ndarray]:
    """
    Generate synthetic linear data for testing.
    
    Args:
        n_samples: Number of samples
        noise: Standard deviation of noise
        true_weights: True weights (if None, random weights are generated)
        true_bias: True bias term
    
    Returns:
        X: Features (n_samples, n_features)
        y: Target values (n_samples,)
    """
    if true_weights is None:
        true_weights = np.array([3.5, -1.2, 0.8])
    
    n_features = len(true_weights)
    X = np.random.randn(n_samples, n_features)
    
    # Generate target values with noise
    y = np.dot(X, true_weights) + true_bias + np.random.normal(0, noise, n_samples)
    
    return X, y

def plot_training_progress(model: LinearRegression) -> None:
    """Plot the cost history during training."""
    plt.figure(figsize=(10, 6))
    plt.plot(model.cost_history)
    plt.title('Training Progress: Cost vs Iteration')
    plt.xlabel('Iteration')
    plt.ylabel('Cost (MSE)')
    plt.grid(True)
    plt.show()

def plot_predictions(X: np.ndarray, y_true: np.ndarray, y_pred: np.ndarray, 
                    feature_idx: int = 0) -> None:
    """Plot actual vs predicted values."""
    plt.figure(figsize=(10, 6))
    
    # Sort by feature values for better visualization
    sort_idx = np.argsort(X[:, feature_idx])
    X_sorted = X[sort_idx, feature_idx]
    y_true_sorted = y_true[sort_idx]
    y_pred_sorted = y_pred[sort_idx]
    
    plt.scatter(X_sorted, y_true_sorted, alpha=0.6, label='Actual', color='blue')
    plt.scatter(X_sorted, y_pred_sorted, alpha=0.6, label='Predicted', color='red')
    plt.xlabel(f'Feature {feature_idx}')
    plt.ylabel('Target')
    plt.title('Actual vs Predicted Values')
    plt.legend()
    plt.grid(True)
    plt.show()

# ============================================================================
# 4. COMPARISON WITH SCIKIT-LEARN
# ============================================================================

def compare_with_sklearn(X: np.ndarray, y: np.ndarray) -> dict:
    """Compare our implementation with scikit-learn."""
    try:
        from sklearn.linear_model import LinearRegression as SklearnLinearRegression
        from sklearn.metrics import mean_squared_error as sklearn_mse
        from sklearn.metrics import r2_score as sklearn_r2
        
        # Our implementation
        our_model = LinearRegression(learning_rate=0.01, max_iterations=1000)
        our_model.fit(X, y)
        our_predictions = our_model.predict(X)
        
        # Scikit-learn implementation
        sklearn_model = SklearnLinearRegression()
        sklearn_model.fit(X, y)
        sklearn_predictions = sklearn_model.predict(X)
        
        # Compare results
        comparison = {
            'our_mse': mean_squared_error(y, our_predictions),
            'sklearn_mse': sklearn_mse(y, sklearn_predictions),
            'our_r2': r_squared_score(y, our_predictions),
            'sklearn_r2': sklearn_r2(y, sklearn_predictions),
            'our_weights': our_model.weights,
            'sklearn_weights': sklearn_model.coef_,
            'our_bias': our_model.bias,
            'sklearn_bias': sklearn_model.intercept_
        }
        
        return comparison
        
    except ImportError:
        print("Scikit-learn not available for comparison")
        return {}

# ============================================================================
# 5. ADVANCED FEATURES
# ============================================================================

class LinearRegressionWithRegularization(LinearRegression):
    """Linear regression with L1 (Lasso) and L2 (Ridge) regularization."""
    
    def __init__(self, learning_rate: float = 0.01, max_iterations: int = 1000,
                 l1_penalty: float = 0.0, l2_penalty: float = 0.0):
        super().__init__(learning_rate, max_iterations)
        self.l1_penalty = l1_penalty
        self.l2_penalty = l2_penalty
    
    def _compute_cost(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Compute cost with regularization."""
        mse = super()._compute_cost(y_true, y_pred)
        
        # Add regularization terms
        l1_reg = self.l1_penalty * np.sum(np.abs(self.weights))
        l2_reg = self.l2_penalty * np.sum(self.weights ** 2) / 2
        
        return mse + l1_reg + l2_reg
    
    def _compute_gradients(self, X: np.ndarray, y_true: np.ndarray, y_pred: np.ndarray) -> Tuple[np.ndarray, float]:
        """Compute gradients with regularization."""
        dw, db = super()._compute_gradients(X, y_true, y_pred)
        
        # Add regularization gradients
        if self.l1_penalty > 0:
            dw += self.l1_penalty * np.sign(self.weights)
        if self.l2_penalty > 0:
            dw += self.l2_penalty * self.weights
        
        return dw, db

# ============================================================================
# 6. EXERCISES
# ============================================================================

def exercises():
    """Practice exercises for linear regression."""
    
    print("\n" + "="*50)
    print("LINEAR REGRESSION EXERCISES")
    print("="*50)
    
    # Exercise 1: Implement mini-batch gradient descent
    print("\nExercise 1: Mini-batch Gradient Descent")
    # Modify the fit method to use mini-batch gradient descent
    # Your code here:
    # class MiniBatchLinearRegression(LinearRegression):
    #     ...
    
    # Exercise 2: Implement stochastic gradient descent
    print("\nExercise 2: Stochastic Gradient Descent")
    # Implement SGD with learning rate scheduling
    # Your code here:
    # class SGDLinearRegression(LinearRegression):
    #     ...
    
    # Exercise 3: Feature scaling
    print("\nExercise 3: Feature Scaling")
    # Implement standardization and normalization
    # Your code here:
    # def standardize_features(X):
    #     ...
    # def normalize_features(X):
    #     ...

# ============================================================================
# 7. MINI PROJECT: House Price Prediction
# ============================================================================

def house_price_prediction_project():
    """Mini project: Predict house prices using linear regression."""
    
    print("\n" + "="*50)
    print("MINI PROJECT: House Price Prediction")
    print("="*50)
    
    # Generate synthetic house data
    np.random.seed(42)
    n_samples = 1000
    
    # Features: square footage, bedrooms, bathrooms, age
    square_footage = np.random.normal(2000, 500, n_samples)
    bedrooms = np.random.randint(1, 6, n_samples)
    bathrooms = np.random.randint(1, 4, n_samples)
    age = np.random.randint(0, 50, n_samples)
    
    # Create feature matrix
    X = np.column_stack([square_footage, bedrooms, bathrooms, age])
    
    # Generate target prices (with some realistic relationships)
    base_price = 200000
    price_per_sqft = 100
    bedroom_bonus = 25000
    bathroom_bonus = 15000
    age_penalty = 1000
    
    y = (base_price + 
         price_per_sqft * square_footage + 
         bedroom_bonus * bedrooms + 
         bathroom_bonus * bathrooms - 
         age_penalty * age + 
         np.random.normal(0, 10000, n_samples))
    
    # Split data (simple train/test split)
    train_size = int(0.8 * n_samples)
    X_train, X_test = X[:train_size], X[train_size:]
    y_train, y_test = y[:train_size], y[train_size:]
    
    # Train model
    model = LinearRegression(learning_rate=0.0001, max_iterations=2000)
    model.fit(X_train, y_train, verbose=True)
    
    # Make predictions
    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)
    
    # Evaluate model
    train_metrics = evaluate_model(y_train, y_pred_train)
    test_metrics = evaluate_model(y_test, y_pred_test)
    
    print("\nTraining Metrics:")
    for metric, value in train_metrics.items():
        print(f"  {metric.upper()}: {value:.4f}")
    
    print("\nTest Metrics:")
    for metric, value in test_metrics.items():
        print(f"  {metric.upper()}: {value:.4f}")
    
    # Show learned parameters
    weights, bias = model.get_parameters()
    feature_names = ['Square Footage', 'Bedrooms', 'Bathrooms', 'Age']
    
    print("\nLearned Parameters:")
    print(f"  Bias: ${bias:,.2f}")
    for name, weight in zip(feature_names, weights):
        print(f"  {name}: ${weight:,.2f}")
    
    # Plot training progress
    plot_training_progress(model)
    
    return model, train_metrics, test_metrics

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("Machine Learning Algorithms: Linear Regression from Scratch")
    print("="*70)
    
    # Generate sample data
    print("Generating sample data...")
    X, y = generate_linear_data(n_samples=100, noise=0.5)
    
    # Train model
    print("Training linear regression model...")
    model = LinearRegression(learning_rate=0.01, max_iterations=1000)
    model.fit(X, y, verbose=True)
    
    # Make predictions
    y_pred = model.predict(X)
    
    # Evaluate model
    metrics = evaluate_model(y, y_pred)
    print("\nModel Performance:")
    for metric, value in metrics.items():
        print(f"  {metric.upper()}: {value:.4f}")
    
    # Compare with scikit-learn
    print("\nComparing with scikit-learn...")
    comparison = compare_with_sklearn(X, y)
    if comparison:
        print(f"  Our MSE: {comparison['our_mse']:.4f}")
        print(f"  Sklearn MSE: {comparison['sklearn_mse']:.4f}")
        print(f"  Our R²: {comparison['our_r2']:.4f}")
        print(f"  Sklearn R²: {comparison['sklearn_r2']:.4f}")
    
    # Plot results
    print("\nPlotting results...")
    plot_training_progress(model)
    plot_predictions(X, y, y_pred)
    
    # Run exercises
    exercises()
    
    # Run mini project
    house_price_prediction_project()
    
    print("\n" + "="*50)
    print("Linear regression module completed! Practice the exercises above.")
    print("="*50)
