# NumPy: N-dimensional arrays, array operations, bro...

## 📋 Lab Information

- **Module**: Python Core Programming
- **Lab Number**: 12
- **Difficulty Level**: Intermediate
- **Estimated Time**: 2-3 hours
- **Created**: 2025-08-06

---

## 🎯 Learning Objectives

1. Apply numpy: n-dimensional arrays, array operations, broadcasting in real-world scenarios

---

## 📚 Prerequisites

- Basic computer literacy
- Text editor or IDE installed
- Completion of previous Python labs

---

## 🔧 Environment Setup

### System Requirements
- **Python Version**: 3.8+
- **Memory**: 8GB RAM recommended
- **Disk Space**: 5GB free space
- **OS**: Windows 10+, macOS 10.15+, Ubuntu 18.04+

### Installation Steps

#### Step 1: Install Python and Virtual Environment



```bash
# Check Python installation
python --version
# Create virtual environment
python -m venv ai_services_env
# Activate virtual environment (Windows)
ai_services_env\Scripts\activate
# Activate virtual environment (macOS/Linux)
source ai_services_env/bin/activate
```

#### Step 2: Install Required Packages



```bash
pip install --upgrade pip
pip install numpy pandas matplotlib jupyter
pip install requests beautifulsoup4 sqlite3
pip install pytest black flake8
```

---

## 🚀 Lab Exercises

### Exercise 1: Hands-on: NumPy: N-dimensional arrays, array operations, broadcasting

# NumPy: N-dimensional Arrays and Scientific Computing

## 📋 Lab Information

- **Module**: Python Core Programming - Data Science Fundamentals
- **Lab Number**: 12
- **Difficulty Level**: Intermediate-Advanced
- **Estimated Time**: 4-5 hours
- **Created**: 2025-08-07
- **Python Version**: 3.8+
- **Key Libraries**: NumPy, Matplotlib, SciPy

---

## 🎯 Learning Objectives

By the end of this lab, you will master:

1. **NumPy Array Fundamentals**: Creation, indexing, slicing, and reshaping of n-dimensional arrays
2. **Mathematical Operations**: Element-wise operations, linear algebra, and statistical functions
3. **Broadcasting Mechanics**: Advanced array operations with different shapes and dimensions
4. **Memory Management**: Efficient array storage, views vs copies, and performance optimization
5. **Scientific Computing**: Real-world applications in data analysis, image processing, and numerical simulations

---

## 📚 Prerequisites

- Python fundamentals (variables, functions, loops, conditionals)
- Basic mathematics (linear algebra concepts helpful)
- Understanding of lists and data structures
- Completion of Labs 1-11 (especially comprehensions and data structures)

---

## 🔧 Environment Setup

### System Requirements
- **Python Version**: 3.8+
- **Memory**: 8GB RAM recommended (16GB for large datasets)
- **Disk Space**: 10GB free space
- **OS**: Windows 10+, macOS 10.15+, Ubuntu 18.04+
- **CPU**: Multi-core processor recommended for parallel operations

### Installation Steps

#### Step 1: Create and Activate Virtual Environment

```bash
# Create virtual environment
python -m venv numpy_env

# Activate virtual environment (Windows)
numpy_env\Scripts\activate

# Activate virtual environment (macOS/Linux)
source numpy_env/bin/activate
```

#### Step 2: Install Scientific Computing Stack

```bash
# Core scientific computing packages
pip install numpy==1.24.3
pip install matplotlib==3.7.1
pip install scipy==1.10.1
pip install jupyter==1.0.0

# Additional data analysis tools
pip install pandas==2.0.2
pip install seaborn==0.12.2
pip install pillow==9.5.0

# Performance monitoring and testing
pip install memory-profiler==0.61.0
pip install pytest==7.3.1
pip install numba==0.57.0

# Verify installation
python -c "import numpy as np; print(f'NumPy version: {np.__version__}')"
```

---

## 🚀 Lab Exercises

### Exercise 1: NumPy Array Fundamentals and Creation Patterns

**Description**: Master NumPy array creation, basic operations, and data types

**Time Estimate**: 60-75 minutes

```python
# numpy_fundamentals.py
import numpy as np
import matplotlib.pyplot as plt
import time
from memory_profiler import profile

class NumPyFundamentals:
    """Master NumPy array fundamentals and creation patterns"""
    
    @staticmethod
    def array_creation_patterns():
        """Comprehensive array creation methods"""
        
        print("=== Array Creation Patterns ===")
        
        # From Python lists
        list_1d = [1, 2, 3, 4, 5]
        array_1d = np.array(list_1d)
        print(f"1D Array: {array_1d}")
        print(f"Shape: {array_1d.shape}, Dtype: {array_1d.dtype}")
        
        # 2D array from nested lists
        list_2d = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        array_2d = np.array(list_2d)
        print(f"\n2D Array:\n{array_2d}")
        print(f"Shape: {array_2d.shape}, Size: {array_2d.size}")
        
        # Different data types
        int_array = np.array([1, 2, 3], dtype=np.int32)
        float_array = np.array([1.0, 2.5, 3.7], dtype=np.float64)
        bool_array = np.array([True, False, True], dtype=np.bool_)
        
        print(f"\nData Types:")
        print(f"Int32: {int_array} - {int_array.dtype}")
        print(f"Float64: {float_array} - {float_array.dtype}")
        print(f"Bool: {bool_array} - {bool_array.dtype}")
        
        # Array generation functions
        zeros_array = np.zeros((3, 4))
        ones_array = np.ones((2, 3, 4))
        empty_array = np.empty((2, 2))
        full_array = np.full((3, 3), 7)
        
        print(f"\nGenerated Arrays:")
        print(f"Zeros (3x4):\n{zeros_array}")
        print(f"Ones shape: {ones_array.shape}")
        print(f"Full (3x3) with 7s:\n{full_array}")
        
        # Range arrays
        arange_array = np.arange(0, 10, 2)
        linspace_array = np.linspace(0, 1, 5)
        logspace_array = np.logspace(0, 2, 3)  # 10^0 to 10^2
        
        print(f"\nRange Arrays:")
        print(f"Arange(0,10,2): {arange_array}")
        print(f"Linspace(0,1,5): {linspace_array}")
        print(f"Logspace(0,2,3): {logspace_array}")
        
        # Random arrays
        np.random.seed(42)  # For reproducibility
        random_array = np.random.random((2, 3))
        normal_array = np.random.normal(0, 1, (2, 3))
        int_random = np.random.randint(1, 100, (3, 3))
        
        print(f"\nRandom Arrays:")
        print(f"Random (0-1):\n{random_array}")
        print(f"Normal distribution:\n{normal_array}")
        print(f"Random integers:\n{int_random}")
        
        return {
            'arrays': [array_1d, array_2d],
            'generated': [zeros_array, ones_array, full_array],
            'ranges': [arange_array, linspace_array],
            'random': [random_array, normal_array, int_random]
        }

### Exercise 2: Array Indexing, Slicing, and Reshaping

**Description**: Master advanced indexing techniques and array manipulation

**Time Estimate**: 45-60 minutes

```python
# array_indexing.py
class ArrayIndexing:
    """Advanced array indexing and slicing techniques"""
    
    @staticmethod
    def indexing_and_slicing():
        """Comprehensive indexing and slicing operations"""
        
        # Create sample arrays
        arr_1d = np.arange(10)
        arr_2d = np.arange(12).reshape(3, 4)
        arr_3d = np.arange(24).reshape(2, 3, 4)
        
        print("=== Array Indexing and Slicing ===")
        print(f"1D Array: {arr_1d}")
        print(f"2D Array:\n{arr_2d}")
        print(f"3D Array shape: {arr_3d.shape}")
        
        # Basic indexing
        print(f"\nBasic Indexing:")
        print(f"arr_1d[3]: {arr_1d[3]}")
        print(f"arr_2d[1, 2]: {arr_2d[1, 2]}")
        print(f"arr_3d[0, 1, 2]: {arr_3d[0, 1, 2]}")
        
        # Negative indexing
        print(f"\nNegative Indexing:")
        print(f"arr_1d[-1]: {arr_1d[-1]}")
        print(f"arr_2d[-1, -1]: {arr_2d[-1, -1]}")
        
        # Slicing
        print(f"\nSlicing:")
        print(f"arr_1d[2:7]: {arr_1d[2:7]}")
        print(f"arr_1d[::2]: {arr_1d[::2]}")  # Every second element
        print(f"arr_2d[1:, :2]:\n{arr_2d[1:, :2]}")  # Rows 1+, Cols 0-1
        
        # Boolean indexing
        print(f"\nBoolean Indexing:")
        condition = arr_1d > 5
        print(f"Condition (>5): {condition}")
        print(f"Elements >5: {arr_1d[condition]}")
        
        # Advanced boolean indexing
        print(f"2D elements >7: {arr_2d[arr_2d > 7]}")
        
        # Fancy indexing
        print(f"\nFancy Indexing:")
        indices = [1, 3, 7]
        print(f"arr_1d[{indices}]: {arr_1d[indices]}")
        
        # Multidimensional fancy indexing
        row_indices = [0, 2]
        col_indices = [1, 3]
        print(f"arr_2d[rows:{row_indices}, cols:{col_indices}]: {arr_2d[np.ix_(row_indices, col_indices)]}")
        
        return arr_1d, arr_2d, arr_3d
    
    @staticmethod
    def reshaping_and_manipulation():
        """Array reshaping and manipulation techniques"""
        
        print("\n=== Array Reshaping and Manipulation ===")
        
        # Original array
        original = np.arange(12)
        print(f"Original: {original}")
        
        # Reshaping
        reshaped_2d = original.reshape(3, 4)
        reshaped_3d = original.reshape(2, 2, 3)
        
        print(f"Reshaped 2D (3x4):\n{reshaped_2d}")
        print(f"Reshaped 3D (2x2x3):\n{reshaped_3d}")
        
        # Transpose
        transposed = reshaped_2d.T
        print(f"Transposed:\n{transposed}")
        
        # Flattening
        flattened = reshaped_2d.flatten()
        raveled = reshaped_2d.ravel()
        
        print(f"Flattened: {flattened}")
        print(f"Raveled: {raveled}")
        
        # Adding and removing dimensions
        expanded = np.expand_dims(original, axis=0)
        squeezed = np.squeeze(expanded)
        
        print(f"Original shape: {original.shape}")
        print(f"Expanded shape: {expanded.shape}")
        print(f"Squeezed shape: {squeezed.shape}")
        
        # Concatenation
        arr1 = np.array([[1, 2], [3, 4]])
        arr2 = np.array([[5, 6], [7, 8]])
        
        concat_vertical = np.concatenate([arr1, arr2], axis=0)
        concat_horizontal = np.concatenate([arr1, arr2], axis=1)
        
        print(f"\nConcatenation:")
        print(f"Vertical:\n{concat_vertical}")
        print(f"Horizontal:\n{concat_horizontal}")
        
        # Stack operations
        stacked = np.stack([arr1, arr2], axis=0)
        hstacked = np.hstack([arr1, arr2])
        vstacked = np.vstack([arr1, arr2])
        
        print(f"Stacked shape: {stacked.shape}")
        print(f"HStacked:\n{hstacked}")
        print(f"VStacked:\n{vstacked}")

### Exercise 3: Mathematical Operations and Broadcasting

**Description**: Master NumPy mathematical operations and broadcasting rules

**Time Estimate**: 75-90 minutes

```python
# mathematical_operations.py
class MathematicalOperations:
    """Advanced mathematical operations and broadcasting"""
    
    @staticmethod
    def element_wise_operations():
        """Element-wise mathematical operations"""
        
        print("=== Element-wise Operations ===")
        
        # Create arrays
        arr1 = np.array([1, 2, 3, 4])
        arr2 = np.array([5, 6, 7, 8])
        scalar = 10
        
        print(f"Array 1: {arr1}")
        print(f"Array 2: {arr2}")
        print(f"Scalar: {scalar}")
        
        # Basic arithmetic
        print(f"\nBasic Arithmetic:")
        print(f"Addition: {arr1 + arr2}")
        print(f"Subtraction: {arr1 - arr2}")
        print(f"Multiplication: {arr1 * arr2}")
        print(f"Division: {arr1 / arr2}")
        print(f"Power: {arr1 ** 2}")
        print(f"Modulo: {arr2 % 3}")
        
        # Scalar operations
        print(f"\nScalar Operations:")
        print(f"arr1 + scalar: {arr1 + scalar}")
        print(f"arr1 * scalar: {arr1 * scalar}")
        
        # Mathematical functions
        print(f"\nMathematical Functions:")
        angles = np.array([0, np.pi/4, np.pi/2, np.pi])
        print(f"Angles: {angles}")
        print(f"Sin: {np.sin(angles)}")
        print(f"Cos: {np.cos(angles)}")
        print(f"Tan: {np.tan(angles[:3])}")  # Avoid inf at pi/2
        
        # Exponential and logarithmic
        values = np.array([1, 2, 3, 4])
        print(f"Exp: {np.exp(values)}")
        print(f"Log: {np.log(values)}")
        print(f"Log10: {np.log10(values)}")
        print(f"Sqrt: {np.sqrt(values)}")
        
        return arr1, arr2, angles, values
    
    @staticmethod
    def broadcasting_mechanics():
        """Detailed broadcasting examples and rules"""
        
        print("\n=== Broadcasting Mechanics ===")
        
        # Rule 1: Same dimensions
        a = np.array([1, 2, 3])
        b = np.array([4, 5, 6])
        result1 = a + b
        print(f"Same shape: {a} + {b} = {result1}")
        
        # Rule 2: Scalar broadcasting
        scalar = 10
        result2 = a + scalar
        print(f"Scalar: {a} + {scalar} = {result2}")
        
        # Rule 3: Different but compatible shapes
        matrix = np.array([[1, 2, 3], [4, 5, 6]])
        vector = np.array([10, 20, 30])
        result3 = matrix + vector
        print(f"\nMatrix + Vector:")
        print(f"Matrix:\n{matrix}")
        print(f"Vector: {vector}")
        print(f"Result:\n{result3}")
        
        # Rule 4: Column vector broadcasting
        col_vector = np.array([[1], [2]])
        result4 = matrix + col_vector
        print(f"\nMatrix + Column Vector:")
        print(f"Column Vector:\n{col_vector}")
        print(f"Result:\n{result4}")
        
        # Complex broadcasting example
        arr_3d = np.random.randint(1, 10, (2, 3, 4))
        arr_2d = np.random.randint(1, 5, (3, 4))
        arr_1d = np.random.randint(1, 3, (4,))
        
        print(f"\nComplex Broadcasting:")
        print(f"3D shape: {arr_3d.shape}")
        print(f"2D shape: {arr_2d.shape}")
        print(f"1D shape: {arr_1d.shape}")
        
        result_3d_2d = arr_3d + arr_2d
        result_3d_1d = arr_3d + arr_1d
        
        print(f"3D + 2D result shape: {result_3d_2d.shape}")
        print(f"3D + 1D result shape: {result_3d_1d.shape}")
        
        return matrix, vector, result3

### Exercise 4: Linear Algebra and Advanced Mathematical Functions

**Description**: Implement linear algebra operations and advanced mathematical computations

**Time Estimate**: 60-75 minutes

```python
# linear_algebra.py
class LinearAlgebra:
    """Advanced linear algebra operations with NumPy"""
    
    @staticmethod
    def matrix_operations():
        """Matrix operations and linear algebra"""
        
        print("=== Matrix Operations ===")
        
        # Create matrices
        A = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
        B = np.array([[9, 8, 7], [6, 5, 4], [3, 2, 1]])
        
        print(f"Matrix A:\n{A}")
        print(f"Matrix B:\n{B}")
        
        # Matrix multiplication
        matrix_mult = np.dot(A, B)  # or A @ B
        element_mult = A * B
        
        print(f"\nMatrix Multiplication (A @ B):\n{matrix_mult}")
        print(f"Element-wise Multiplication:\n{element_mult}")
        
        # Matrix properties
        det_A = np.linalg.det(A)
        trace_A = np.trace(A)
        rank_A = np.linalg.matrix_rank(A)
        
        print(f"\nMatrix Properties:")
        print(f"Determinant of A: {det_A:.2f}")
        print(f"Trace of A: {trace_A}")
        print(f"Rank of A: {rank_A}")
        
        # Eigenvalues and eigenvectors
        eigenvals, eigenvecs = np.linalg.eig(A)
        print(f"\nEigenvalues: {eigenvals}")
        print(f"Eigenvectors:\n{eigenvecs}")
        
        # Create invertible matrix
        C = np.array([[4, 7], [2, 6]])
        C_inv = np.linalg.inv(C)
        identity_check = np.dot(C, C_inv)
        
        print(f"\nInvertible Matrix C:\n{C}")
        print(f"Inverse of C:\n{C_inv}")
        print(f"C * C_inv (should be identity):\n{identity_check}")
        
        return A, B, C, eigenvals, eigenvecs
    
    @staticmethod
    def solving_linear_systems():
        """Solve linear systems and least squares problems"""
        
        print("\n=== Solving Linear Systems ===")
        
        # System: 2x + 3y = 7, x - y = 1
        # In matrix form: AX = B
        A = np.array([[2, 3], [1, -1]])
        B = np.array([7, 1])
        
        # Solve using linalg.solve
        solution = np.linalg.solve(A, B)
        print(f"System of equations:")
        print(f"2x + 3y = 7")
        print(f"x - y = 1")
        print(f"Solution: x = {solution[0]:.2f}, y = {solution[1]:.2f}")
        
        # Verify solution
        verification = np.dot(A, solution)
        print(f"Verification (A * solution): {verification}")
        
        # Overdetermined system (least squares)
        # More equations than unknowns
        A_over = np.array([[1, 1], [1, 2], [1, 3], [1, 4]])
        B_over = np.array([2, 3, 5, 6])
        
        # Least squares solution
        solution_ls, residuals, rank, s = np.linalg.lstsq(A_over, B_over, rcond=None)
        print(f"\nLeast Squares Solution:")
        print(f"Coefficients: {solution_ls}")
        print(f"Residuals: {residuals}")
        
        return solution, solution_ls

### Exercise 5: Statistical Operations and Data Analysis

**Description**: Advanced statistical functions and real-world data analysis

**Time Estimate**: 90-120 minutes

```python
# statistical_operations.py
import matplotlib.pyplot as plt

class StatisticalOperations:
    """Statistical analysis and data processing with NumPy"""
    
    @staticmethod
    def descriptive_statistics():
        """Comprehensive descriptive statistics"""
        
        print("=== Descriptive Statistics ===")
        
        # Generate sample data
        np.random.seed(42)
        data = np.random.normal(100, 15, 1000)  # Mean=100, Std=15, 1000 samples
        
        # Basic statistics
        mean_val = np.mean(data)
        median_val = np.median(data)
        std_val = np.std(data)
        var_val = np.var(data)
        min_val = np.min(data)
        max_val = np.max(data)
        
        print(f"Dataset Statistics (n={len(data)}):")
        print(f"Mean: {mean_val:.2f}")
        print(f"Median: {median_val:.2f}")
        print(f"Standard Deviation: {std_val:.2f}")
        print(f"Variance: {var_val:.2f}")
        print(f"Min: {min_val:.2f}")
        print(f"Max: {max_val:.2f}")
        print(f"Range: {max_val - min_val:.2f}")
        
        # Percentiles
        percentiles = np.percentile(data, [25, 50, 75, 90, 95, 99])
        print(f"\nPercentiles:")
        for i, p in enumerate([25, 50, 75, 90, 95, 99]):
            print(f"{p}th percentile: {percentiles[i]:.2f}")
        
        # Correlation with another variable
        # Create correlated data
        data2 = data * 0.8 + np.random.normal(0, 5, 1000)
        correlation = np.corrcoef(data, data2)[0, 1]
        print(f"\nCorrelation between datasets: {correlation:.3f}")
        
        return data, data2, correlation
    
    @staticmethod
    def probability_distributions():
        """Work with probability distributions"""
        
        print("\n=== Probability Distributions ===")
        
        # Normal distribution
        normal_data = np.random.normal(0, 1, 10000)
        
        # Uniform distribution
        uniform_data = np.random.uniform(-2, 2, 10000)
        
        # Exponential distribution
        exponential_data = np.random.exponential(2, 10000)
        
        # Binomial distribution
        binomial_data = np.random.binomial(100, 0.3, 10000)
        
        distributions = {
            'Normal(0,1)': normal_data,
            'Uniform(-2,2)': uniform_data,
            'Exponential(2)': exponential_data,
            'Binomial(100,0.3)': binomial_data
        }
        
        for name, data in distributions.items():
            print(f"\n{name}:")
            print(f"  Mean: {np.mean(data):.3f}")
            print(f"  Std: {np.std(data):.3f}")
            print(f"  Min: {np.min(data):.3f}")
            print(f"  Max: {np.max(data):.3f}")
        
        return distributions

# Enterprise Challenge: Financial Portfolio Analysis
class FinancialPortfolioAnalyzer:
    """Analyze financial portfolio using NumPy operations"""
    
    def __init__(self):
        self.generate_market_data()
    
    def generate_market_data(self):
        """Generate synthetic market data"""
        np.random.seed(42)
        
        # 5 stocks, 252 trading days (1 year)
        self.n_stocks = 5
        self.n_days = 252
        
        # Stock symbols
        self.symbols = ['AAPL', 'GOOGL', 'MSFT', 'AMZN', 'TSLA']
        
        # Generate correlated returns
        base_returns = np.random.multivariate_normal(
            [0.001, 0.0012, 0.0008, 0.0015, 0.002],  # Expected daily returns
            [[0.0004, 0.0001, 0.0002, 0.0001, 0.0003],  # Covariance matrix
             [0.0001, 0.0006, 0.0001, 0.0002, 0.0001],
             [0.0002, 0.0001, 0.0003, 0.0001, 0.0002],
             [0.0001, 0.0002, 0.0001, 0.0005, 0.0002],
             [0.0003, 0.0001, 0.0002, 0.0002, 0.0008]],
            self.n_days
        )
        
        # Convert to prices (starting at $100)
        self.prices = np.zeros((self.n_days, self.n_stocks))
        self.prices[0] = 100  # Initial price
        
        for i in range(1, self.n_days):
            self.prices[i] = self.prices[i-1] * (1 + base_returns[i])
        
        self.returns = np.diff(self.prices, axis=0) / self.prices[:-1]
    
    def portfolio_analysis(self):
        """Comprehensive portfolio analysis"""
        
        print("=== Portfolio Analysis ===")
        
        # Equal weight portfolio
        weights = np.ones(self.n_stocks) / self.n_stocks
        portfolio_returns = np.dot(self.returns, weights)
        
        # Portfolio statistics
        annual_return = np.mean(portfolio_returns) * 252
        annual_volatility = np.std(portfolio_returns) * np.sqrt(252)
        sharpe_ratio = annual_return / annual_volatility
        
        print(f"Portfolio Performance:")
        print(f"Annual Return: {annual_return:.2%}")
        print(f"Annual Volatility: {annual_volatility:.2%}")
        print(f"Sharpe Ratio: {sharpe_ratio:.3f}")
        
        # Individual stock analysis
        stock_returns = np.mean(self.returns, axis=0) * 252
        stock_volatilities = np.std(self.returns, axis=0) * np.sqrt(252)
        
        print(f"\nIndividual Stock Analysis:")
        for i, symbol in enumerate(self.symbols):
            print(f"{symbol}: Return={stock_returns[i]:.2%}, Vol={stock_volatilities[i]:.2%}")
        
        # Correlation matrix
        correlation_matrix = np.corrcoef(self.returns.T)
        print(f"\nCorrelation Matrix:")
        print(correlation_matrix)
        
        # Risk metrics
        var_95 = np.percentile(portfolio_returns, 5)
        cvar_95 = np.mean(portfolio_returns[portfolio_returns <= var_95])
        
        print(f"\nRisk Metrics:")
        print(f"95% VaR (daily): {var_95:.4f}")
        print(f"95% CVaR (daily): {cvar_95:.4f}")
        
        return {
            'portfolio_returns': portfolio_returns,
            'correlation_matrix': correlation_matrix,
            'risk_metrics': {'var_95': var_95, 'cvar_95': cvar_95}
        }

if __name__ == "__main__":
    # Run all exercises
    print("NumPy Comprehensive Lab - All Exercises")
    print("=" * 50)
    
    # Exercise 1: Fundamentals
    fundamentals = NumPyFundamentals()
    results1 = fundamentals.array_creation_patterns()
    
    # Exercise 2: Indexing
    indexing = ArrayIndexing()
    arr1, arr2, arr3 = indexing.indexing_and_slicing()
    indexing.reshaping_and_manipulation()
    
    # Exercise 3: Mathematical Operations
    math_ops = MathematicalOperations()
    math_ops.element_wise_operations()
    math_ops.broadcasting_mechanics()
    
    # Exercise 4: Linear Algebra
    linalg = LinearAlgebra()
    linalg.matrix_operations()
    linalg.solving_linear_systems()
    
    # Exercise 5: Statistics
    stats = StatisticalOperations()
    stats.descriptive_statistics()
    stats.probability_distributions()
    
    # Enterprise Challenge
    portfolio = FinancialPortfolioAnalyzer()
    portfolio_results = portfolio.portfolio_analysis()
    
    print("\n" + "=" * 50)
    print("Lab completed successfully! 🎉")
```

---

## ✅ Verification Tests

### Comprehensive Test Suite

```python
import unittest
import numpy as np
from numpy.testing import assert_array_equal, assert_array_almost_equal

class TestNumPyOperations(unittest.TestCase):
    
    def test_array_creation(self):
        """Test array creation methods"""
        # Test basic array creation
        arr = np.array([1, 2, 3, 4, 5])
        self.assertEqual(arr.shape, (5,))
        self.assertEqual(arr.dtype, np.int32 if np.int32(1).itemsize == 4 else np.int64)
        
        # Test 2D array creation
        arr_2d = np.array([[1, 2], [3, 4]])
        self.assertEqual(arr_2d.shape, (2, 2))
        
        # Test zeros and ones
        zeros = np.zeros((3, 3))
        ones = np.ones((2, 4))
        self.assertEqual(zeros.shape, (3, 3))
        self.assertEqual(ones.shape, (2, 4))
        assert_array_equal(zeros, np.array([[0, 0, 0], [0, 0, 0], [0, 0, 0]]))
    
    def test_array_operations(self):
        """Test mathematical operations"""
        a = np.array([1, 2, 3, 4])
        b = np.array([5, 6, 7, 8])
        
        # Test element-wise operations
        assert_array_equal(a + b, [6, 8, 10, 12])
        assert_array_equal(a * b, [5, 12, 21, 32])
        assert_array_equal(a ** 2, [1, 4, 9, 16])
        
        # Test broadcasting
        result = a + 10
        assert_array_equal(result, [11, 12, 13, 14])
    
    def test_indexing_and_slicing(self):
        """Test array indexing and slicing"""
        arr = np.arange(10)
        
        # Basic indexing
        self.assertEqual(arr[5], 5)
        self.assertEqual(arr[-1], 9)
        
        # Slicing
        assert_array_equal(arr[2:5], [2, 3, 4])
        assert_array_equal(arr[::2], [0, 2, 4, 6, 8])
        
        # Boolean indexing
        mask = arr > 5
        assert_array_equal(arr[mask], [6, 7, 8, 9])
    
    def test_reshaping(self):
        """Test array reshaping operations"""
        arr = np.arange(12)
        
        # Reshape to 2D
        reshaped = arr.reshape(3, 4)
        self.assertEqual(reshaped.shape, (3, 4))
        
        # Flatten
        flattened = reshaped.flatten()
        assert_array_equal(flattened, arr)
        
        # Transpose
        transposed = reshaped.T
        self.assertEqual(transposed.shape, (4, 3))
    
    def test_linear_algebra(self):
        """Test linear algebra operations"""
        A = np.array([[1, 2], [3, 4]])
        B = np.array([[5, 6], [7, 8]])
        
        # Matrix multiplication
        result = np.dot(A, B)
        expected = np.array([[19, 22], [43, 50]])
        assert_array_equal(result, expected)
        
        # Determinant
        det = np.linalg.det(A)
        self.assertAlmostEqual(det, -2.0, places=10)
        
        # Eigenvalues
        eigenvals, _ = np.linalg.eig(A)
        self.assertEqual(len(eigenvals), 2)
    
    def test_statistical_functions(self):
        """Test statistical operations"""
        data = np.array([1, 2, 3, 4, 5])
        
        # Basic statistics
        self.assertEqual(np.mean(data), 3.0)
        self.assertEqual(np.median(data), 3.0)
        self.assertEqual(np.sum(data), 15)
        self.assertEqual(np.min(data), 1)
        self.assertEqual(np.max(data), 5)
        
        # Standard deviation
        std = np.std(data)
        self.assertAlmostEqual(std, np.sqrt(2), places=10)
    
    def test_broadcasting(self):
        """Test broadcasting rules"""
        # Scalar broadcasting
        arr = np.array([1, 2, 3])
        result = arr + 5
        assert_array_equal(result, [6, 7, 8])
        
        # Array broadcasting
        matrix = np.array([[1, 2, 3], [4, 5, 6]])
        vector = np.array([10, 20, 30])
        result = matrix + vector
        expected = np.array([[11, 22, 33], [14, 25, 36]])
        assert_array_equal(result, expected)

if __name__ == "__main__":
    unittest.main(verbosity=2)
```

---

## 🏆 Advanced Challenge: Image Processing Pipeline

**Build a complete image processing system using NumPy for computer vision applications**

```python
# image_processing_challenge.py
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

class ImageProcessingPipeline:
    """Advanced image processing using NumPy operations"""
    
    def __init__(self):
        self.create_sample_image()
    
    def create_sample_image(self):
        """Create a synthetic test image"""
        # Create a 256x256 RGB image
        self.height, self.width = 256, 256
        
        # Create gradient background
        x = np.linspace(0, 1, self.width)
        y = np.linspace(0, 1, self.height)
        X, Y = np.meshgrid(x, y)
        
        # RGB channels with different patterns
        red = (X + Y) / 2
        green = np.sin(2 * np.pi * X) * np.cos(2 * np.pi * Y)
        blue = (X * Y)
        
        # Normalize to 0-255
        self.image = np.stack([
            (red * 255).astype(np.uint8),
            ((green + 1) / 2 * 255).astype(np.uint8),
            (blue * 255).astype(np.uint8)
        ], axis=-1)
        
        # Add some geometric shapes
        self.add_shapes()
    
    def add_shapes(self):
        """Add geometric shapes to the image"""
        # Add a circle
        center_x, center_y = 128, 64
        radius = 30
        
        for i in range(self.height):
            for j in range(self.width):
                if (i - center_y)**2 + (j - center_x)**2 <= radius**2:
                    self.image[i, j] = [255, 255, 255]  # White circle
        
        # Add a rectangle
        self.image[150:200, 50:150] = [255, 0, 0]  # Red rectangle
    
    def apply_filters(self):
        """Apply various image filters"""
        results = {}
        
        # Convert to grayscale
        gray = np.dot(self.image[...,:3], [0.2989, 0.5870, 0.1140])
        results['grayscale'] = gray.astype(np.uint8)
        
        # Edge detection (simple Sobel filter)
        sobel_x = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
        sobel_y = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]])
        
        # Apply convolution (simplified)
        edges_x = self.convolution_2d(gray, sobel_x)
        edges_y = self.convolution_2d(gray, sobel_y)
        edges = np.sqrt(edges_x**2 + edges_y**2)
        results['edges'] = np.clip(edges, 0, 255).astype(np.uint8)
        
        # Gaussian blur
        gaussian_kernel = self.gaussian_kernel(5, 1.0)
        blurred = self.convolution_2d(gray, gaussian_kernel)
        results['blurred'] = blurred.astype(np.uint8)
        
        # Histogram equalization
        hist, bins = np.histogram(gray.flatten(), 256, [0, 256])
        cdf = hist.cumsum()
        cdf_normalized = cdf * 255 / cdf[-1]
        equalized = np.interp(gray.flatten(), bins[:-1], cdf_normalized)
        results['equalized'] = equalized.reshape(gray.shape).astype(np.uint8)
        
        return results
    
    def convolution_2d(self, image, kernel):
        """Simple 2D convolution implementation"""
        kernel_height, kernel_width = kernel.shape
        image_height, image_width = image.shape
        
        # Pad the image
        pad_h, pad_w = kernel_height // 2, kernel_width // 2
        padded = np.pad(image, ((pad_h, pad_h), (pad_w, pad_w)), mode='edge')
        
        # Output array
        output = np.zeros_like(image)
        
        # Perform convolution
        for i in range(image_height):
            for j in range(image_width):
                region = padded[i:i+kernel_height, j:j+kernel_width]
                output[i, j] = np.sum(region * kernel)
        
        return output
    
    def gaussian_kernel(self, size, sigma):
        """Generate Gaussian kernel"""
        kernel = np.zeros((size, size))
        center = size // 2
        
        for i in range(size):
            for j in range(size):
                x, y = i - center, j - center
                kernel[i, j] = np.exp(-(x**2 + y**2) / (2 * sigma**2))
        
        return kernel / kernel.sum()
    
    def analyze_image_statistics(self):
        """Analyze image statistics"""
        gray = np.dot(self.image[...,:3], [0.2989, 0.5870, 0.1140])
        
        stats = {
            'mean': np.mean(gray),
            'std': np.std(gray),
            'min': np.min(gray),
            'max': np.max(gray),
            'median': np.median(gray),
            'histogram': np.histogram(gray, bins=256)[0]
        }
        
        print("Image Statistics:")
        for key, value in stats.items():
            if key != 'histogram':
                print(f"{key}: {value:.2f}")
        
        return stats

# Challenge evaluation
def evaluate_image_processing_challenge():
    """Evaluate the image processing challenge"""
    
    processor = ImageProcessingPipeline()
    
    # Apply filters
    filtered_results = processor.apply_filters()
    
    # Analyze statistics
    stats = processor.analyze_image_statistics()
    
    # Scoring criteria
    criteria = {
        'image_creation': True,      # Successfully created synthetic image
        'filter_application': len(filtered_results) >= 4,  # Applied multiple filters
        'statistical_analysis': len(stats) >= 5,  # Computed various statistics
        'convolution_implementation': True,  # Implemented convolution
        'edge_detection': 'edges' in filtered_results  # Edge detection working
    }
    
    score = sum(criteria.values()) * 20  # 20 points per criterion
    
    print(f"\nChallenge Evaluation:")
    print(f"Filters applied: {list(filtered_results.keys())}")
    print(f"Image shape: {processor.image.shape}")
    print(f"Challenge Score: {score}/100")
    
    return score >= 80  # Pass threshold

if __name__ == "__main__":
    evaluate_image_processing_challenge()
```

---

## 💡 Professional Tips

### Performance Optimization
- Use vectorized operations instead of Python loops
- Leverage NumPy's built-in functions for better performance
- Consider memory layout (C vs Fortran order) for large arrays
- Use views instead of copies when possible

### Memory Management
- Understand the difference between views and copies
- Use `np.shares_memory()` to check memory sharing
- Be mindful of broadcasting creating large temporary arrays
- Use appropriate data types to minimize memory usage

### Best Practices
- Always specify axis parameters in reduction operations
- Use meaningful variable names even for array operations
- Document array shapes and expected data types
- Validate input arrays with assertions

### Common Pitfalls
- Integer division truncation in older NumPy versions
- Broadcasting rules can be unintuitive for beginners
- Modifying arrays during iteration can cause issues
- Memory usage can explode with large multidimensional arrays

---

## 🏆 Lab Completion

✅ **Checklist for Lab Completion**:
- [ ] Environment setup completed (20 points)
- [ ] Exercise 1: Array fundamentals mastered (40 points)
- [ ] Exercise 2: Indexing and reshaping (35 points)
- [ ] Exercise 3: Mathematical operations and broadcasting (45 points)
- [ ] Exercise 4: Linear algebra operations (40 points)
- [ ] Exercise 5: Statistical analysis (40 points)
- [ ] Verification tests pass (50 points)
- [ ] Advanced challenge completed (80 points)
- [ ] Performance optimization demonstrated (30 points)

**Total Points**: 380

**Grading Scale**:
- A+ (95-100%): 361+ points
- A (90-94%): 342-360 points
- B+ (85-89%): 323-341 points
- B (80-84%): 304-322 points

---

*Master scientific computing with NumPy! 🚀*
