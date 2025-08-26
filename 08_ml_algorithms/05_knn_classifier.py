"""
Machine Learning Algorithms: K-Nearest Neighbors Classifier
=========================================================

This module implements the K-Nearest Neighbors (KNN) algorithm from scratch,
including different distance metrics and optimization techniques.
"""

import numpy as np
import matplotlib.pyplot as plt
from typing import List, Tuple, Optional, Union, Dict, Any
from collections import Counter
import time

# ============================================================================
# 1. KNN CLASSIFIER IMPLEMENTATION
# ============================================================================

class KNNClassifier:
    """K-Nearest Neighbors classifier implementation."""
    
    def __init__(self, k: int = 3, distance_metric: str = 'euclidean'):
        """
        Initialize KNN classifier.
        
        Args:
            k: Number of nearest neighbors to consider
            distance_metric: Distance metric ('euclidean', 'manhattan', 'cosine')
        """
        self.k = k
        self.distance_metric = distance_metric
        self.X_train = None
        self.y_train = None
        self.n_classes = None
    
    def fit(self, X: np.ndarray, y: np.ndarray) -> 'KNNClassifier':
        """
        Fit the KNN classifier.
        
        Args:
            X: Training features (n_samples, n_features)
            y: Training labels (n_samples,)
        
        Returns:
            self: Fitted classifier
        """
        self.X_train = X.copy()
        self.y_train = y.copy()
        self.n_classes = len(np.unique(y))
        return self
    
    def _calculate_distance(self, x1: np.ndarray, x2: np.ndarray) -> float:
        """Calculate distance between two points."""
        if self.distance_metric == 'euclidean':
            return np.sqrt(np.sum((x1 - x2) ** 2))
        elif self.distance_metric == 'manhattan':
            return np.sum(np.abs(x1 - x2))
        elif self.distance_metric == 'cosine':
            dot_product = np.dot(x1, x2)
            norm_x1 = np.linalg.norm(x1)
            norm_x2 = np.linalg.norm(x2)
            return 1 - (dot_product / (norm_x1 * norm_x2))
        else:
            raise ValueError(f"Unknown distance metric: {self.distance_metric}")
    
    def _find_nearest_neighbors(self, x: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """Find k nearest neighbors for a given point."""
        distances = []
        for i, x_train in enumerate(self.X_train):
            dist = self._calculate_distance(x, x_train)
            distances.append((dist, i))
        
        # Sort by distance and get k nearest
        distances.sort(key=lambda x: x[0])
        k_nearest_indices = [idx for _, idx in distances[:self.k]]
        k_nearest_distances = [dist for dist, _ in distances[:self.k]]
        
        return np.array(k_nearest_distances), np.array(k_nearest_indices)
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """
        Predict class labels for samples in X.
        
        Args:
            X: Test features (n_samples, n_features)
        
        Returns:
            Predictions (n_samples,)
        """
        if self.X_train is None:
            raise ValueError("Classifier must be fitted before making predictions")
        
        predictions = []
        for x in X:
            _, nearest_indices = self._find_nearest_neighbors(x)
            nearest_labels = self.y_train[nearest_indices]
            
            # Majority vote
            most_common = Counter(nearest_labels).most_common(1)[0][0]
            predictions.append(most_common)
        
        return np.array(predictions)
    
    def predict_proba(self, X: np.ndarray) -> np.ndarray:
        """
        Predict class probabilities for samples in X.
        
        Args:
            X: Test features (n_samples, n_features)
        
        Returns:
            Class probabilities (n_samples, n_classes)
        """
        if self.X_train is None:
            raise ValueError("Classifier must be fitted before making predictions")
        
        probabilities = []
        for x in X:
            _, nearest_indices = self._find_nearest_neighbors(x)
            nearest_labels = self.y_train[nearest_indices]
            
            # Calculate class probabilities
            class_counts = Counter(nearest_labels)
            proba = np.zeros(self.n_classes)
            for class_label, count in class_counts.items():
                proba[class_label] = count / self.k
            probabilities.append(proba)
        
        return np.array(probabilities)

# ============================================================================
# 2. DISTANCE METRICS
# ============================================================================

def demonstrate_distance_metrics():
    """Show different distance metrics."""
    
    print("Distance Metrics:")
    print("-" * 20)
    
    # Create sample points
    x1 = np.array([1, 2, 3])
    x2 = np.array([4, 5, 6])
    
    # Euclidean distance
    euclidean_dist = np.sqrt(np.sum((x1 - x2) ** 2))
    print(f"Euclidean distance: {euclidean_dist:.4f}")
    
    # Manhattan distance
    manhattan_dist = np.sum(np.abs(x1 - x2))
    print(f"Manhattan distance: {manhattan_dist:.4f}")
    
    # Cosine distance
    dot_product = np.dot(x1, x2)
    norm_x1 = np.linalg.norm(x1)
    norm_x2 = np.linalg.norm(x2)
    cosine_similarity = dot_product / (norm_x1 * norm_x2)
    cosine_distance = 1 - cosine_similarity
    print(f"Cosine distance: {cosine_distance:.4f}")

# ============================================================================
# 3. DATA GENERATION AND VISUALIZATION
# ============================================================================

def generate_sample_data(n_samples: int = 100, n_features: int = 2, 
                        n_classes: int = 3, noise: float = 0.1) -> Tuple[np.ndarray, np.ndarray]:
    """Generate synthetic classification data."""
    
    np.random.seed(42)
    
    # Generate centers for each class
    centers = np.random.randn(n_classes, n_features) * 2
    
    X = []
    y = []
    
    samples_per_class = n_samples // n_classes
    
    for class_label in range(n_classes):
        # Generate points around the center
        class_points = centers[class_label] + np.random.randn(samples_per_class, n_features) * noise
        X.extend(class_points)
        y.extend([class_label] * samples_per_class)
    
    return np.array(X), np.array(y)

def plot_knn_results(X: np.ndarray, y: np.ndarray, classifier: KNNClassifier, 
                    title: str = "KNN Classification Results"):
    """Plot KNN classification results."""
    
    # Create a mesh grid for visualization
    x_min, x_max = X[:, 0].min() - 1, X[:, 0].max() + 1
    y_min, y_max = X[:, 1].min() - 1, X[:, 1].max() + 1
    xx, yy = np.meshgrid(np.arange(x_min, x_max, 0.1),
                        np.arange(y_min, y_max, 0.1))
    
    # Predict for all points in the mesh
    mesh_points = np.c_[xx.ravel(), yy.ravel()]
    predictions = classifier.predict(mesh_points)
    predictions = predictions.reshape(xx.shape)
    
    # Plot
    plt.figure(figsize=(10, 8))
    plt.contourf(xx, yy, predictions, alpha=0.3)
    plt.scatter(X[:, 0], X[:, 1], c=y, edgecolors='k', s=50)
    plt.title(title)
    plt.xlabel('Feature 1')
    plt.ylabel('Feature 2')
    plt.colorbar()
    plt.show()

# ============================================================================
# 4. KNN OPTIMIZATION TECHNIQUES
# ============================================================================

class OptimizedKNNClassifier(KNNClassifier):
    """Optimized KNN classifier with KD-tree for faster neighbor search."""
    
    def __init__(self, k: int = 3, distance_metric: str = 'euclidean', use_kdtree: bool = True):
        super().__init__(k, distance_metric)
        self.use_kdtree = use_kdtree
        self.kdtree = None
    
    def fit(self, X: np.ndarray, y: np.ndarray) -> 'OptimizedKNNClassifier':
        """Fit the optimized KNN classifier."""
        super().fit(X, y)
        
        if self.use_kdtree and self.distance_metric == 'euclidean':
            from scipy.spatial import KDTree
            self.kdtree = KDTree(X)
        
        return self
    
    def _find_nearest_neighbors(self, x: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """Find k nearest neighbors using optimized search."""
        if self.use_kdtree and self.kdtree is not None:
            # Use KD-tree for faster search
            distances, indices = self.kdtree.query(x, k=self.k)
            return distances, indices
        else:
            # Fall back to brute force search
            return super()._find_nearest_neighbors(x)

# ============================================================================
# 5. CROSS-VALIDATION FOR K SELECTION
# ============================================================================

def find_optimal_k(X: np.ndarray, y: np.ndarray, k_range: List[int] = None, 
                  cv_folds: int = 5) -> Tuple[int, List[float]]:
    """Find optimal k value using cross-validation."""
    
    if k_range is None:
        k_range = list(range(1, 21))
    
    from sklearn.model_selection import cross_val_score
    
    k_scores = []
    
    for k in k_range:
        knn = KNNClassifier(k=k)
        scores = cross_val_score(knn, X, y, cv=cv_folds, scoring='accuracy')
        k_scores.append(scores.mean())
        print(f"k={k}: CV accuracy = {scores.mean():.4f} (+/- {scores.std() * 2:.4f})")
    
    optimal_k = k_range[np.argmax(k_scores)]
    print(f"\nOptimal k: {optimal_k}")
    
    return optimal_k, k_scores

def plot_k_selection(k_range: List[int], k_scores: List[float]):
    """Plot k selection results."""
    
    plt.figure(figsize=(10, 6))
    plt.plot(k_range, k_scores, 'bo-')
    plt.xlabel('k value')
    plt.ylabel('Cross-validation accuracy')
    plt.title('K Selection for KNN Classifier')
    plt.grid(True)
    plt.show()

# ============================================================================
# 6. COMPARISON WITH SCIKIT-LEARN
# ============================================================================

def compare_with_sklearn(X: np.ndarray, y: np.ndarray, k: int = 3) -> Dict[str, float]:
    """Compare our implementation with scikit-learn."""
    
    try:
        from sklearn.neighbors import KNeighborsClassifier
        from sklearn.metrics import accuracy_score
        from sklearn.model_selection import train_test_split
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
        
        # Our implementation
        our_knn = KNNClassifier(k=k)
        our_knn.fit(X_train, y_train)
        our_predictions = our_knn.predict(X_test)
        our_accuracy = accuracy_score(y_test, our_predictions)
        
        # Scikit-learn implementation
        sklearn_knn = KNeighborsClassifier(n_neighbors=k)
        sklearn_knn.fit(X_train, y_train)
        sklearn_predictions = sklearn_knn.predict(X_test)
        sklearn_accuracy = accuracy_score(y_test, sklearn_predictions)
        
        comparison = {
            'our_accuracy': our_accuracy,
            'sklearn_accuracy': sklearn_accuracy,
            'difference': abs(our_accuracy - sklearn_accuracy)
        }
        
        return comparison
        
    except ImportError:
        print("Scikit-learn not available for comparison")
        return {}

# ============================================================================
# 7. EXERCISES
# ============================================================================

def exercises():
    """Practice exercises for KNN classifier."""
    
    print("\n" + "="*50)
    print("KNN CLASSIFIER EXERCISES")
    print("="*50)
    
    # Exercise 1: Implement weighted KNN
    print("\nExercise 1: Weighted KNN")
    # Modify the KNN classifier to use distance-weighted voting
    # Your code here:
    # class WeightedKNNClassifier(KNNClassifier):
    #     ...
    
    # Exercise 2: Implement different voting schemes
    print("\nExercise 2: Different Voting Schemes")
    # Implement different voting schemes (majority, weighted, etc.)
    # Your code here:
    # def weighted_vote(nearest_labels, nearest_distances):
    #     ...
    
    # Exercise 3: Feature scaling for KNN
    print("\nExercise 3: Feature Scaling")
    # Implement feature scaling and compare performance
    # Your code here:
    # def standardize_features(X):
    #     ...

# ============================================================================
# 8. MINI PROJECT: Handwritten Digit Classification
# ============================================================================

def handwritten_digit_classification():
    """Mini project: Classify handwritten digits using KNN."""
    
    print("\n" + "="*50)
    print("MINI PROJECT: Handwritten Digit Classification")
    print("="*50)
    
    try:
        from sklearn.datasets import load_digits
        from sklearn.model_selection import train_test_split
        from sklearn.metrics import accuracy_score, classification_report
        from sklearn.preprocessing import StandardScaler
        
        # Load digits dataset
        digits = load_digits()
        X, y = digits.data, digits.target
        
        print(f"Dataset shape: {X.shape}")
        print(f"Number of classes: {len(np.unique(y))}")
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.3, random_state=42
        )
        
        # Scale features (important for KNN)
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        
        # Find optimal k
        print("\nFinding optimal k...")
        optimal_k, k_scores = find_optimal_k(X_train_scaled, y_train, k_range=list(range(1, 11)))
        
        # Train final model
        print(f"\nTraining final model with k={optimal_k}...")
        knn = KNNClassifier(k=optimal_k)
        knn.fit(X_train_scaled, y_train)
        
        # Make predictions
        y_pred = knn.predict(X_test_scaled)
        
        # Evaluate
        accuracy = accuracy_score(y_test, y_pred)
        print(f"\nTest accuracy: {accuracy:.4f}")
        
        # Classification report
        print("\nClassification Report:")
        print(classification_report(y_test, y_pred))
        
        # Plot some examples
        plt.figure(figsize=(12, 6))
        for i in range(10):
            plt.subplot(2, 5, i + 1)
            plt.imshow(X_test[i].reshape(8, 8), cmap='gray')
            plt.title(f'True: {y_test[i]}\nPred: {y_pred[i]}')
            plt.axis('off')
        plt.tight_layout()
        plt.show()
        
        return knn, accuracy
        
    except ImportError:
        print("Scikit-learn not available for digit classification")
        return None, None

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("Machine Learning Algorithms: K-Nearest Neighbors Classifier")
    print("="*70)
    
    # Demonstrate distance metrics
    demonstrate_distance_metrics()
    
    # Generate sample data
    print("\nGenerating sample data...")
    X, y = generate_sample_data(n_samples=150, n_features=2, n_classes=3)
    
    # Train KNN classifier
    print("Training KNN classifier...")
    knn = KNNClassifier(k=3)
    knn.fit(X, y)
    
    # Make predictions
    predictions = knn.predict(X)
    accuracy = np.mean(predictions == y)
    print(f"Training accuracy: {accuracy:.4f}")
    
    # Plot results
    plot_knn_results(X, y, knn, "KNN Classification (k=3)")
    
    # Find optimal k
    print("\nFinding optimal k...")
    optimal_k, k_scores = find_optimal_k(X, y, k_range=list(range(1, 11)))
    plot_k_selection(list(range(1, 11)), k_scores)
    
    # Compare with scikit-learn
    print("\nComparing with scikit-learn...")
    comparison = compare_with_sklearn(X, y, k=3)
    if comparison:
        print(f"Our accuracy: {comparison['our_accuracy']:.4f}")
        print(f"Sklearn accuracy: {comparison['sklearn_accuracy']:.4f}")
        print(f"Difference: {comparison['difference']:.4f}")
    
    # Run exercises
    exercises()
    
    # Run mini project
    knn_digits, accuracy_digits = handwritten_digit_classification()
    
    print("\n" + "="*50)
    print("KNN classifier module completed! Practice the exercises above.")
    print("="*50)
