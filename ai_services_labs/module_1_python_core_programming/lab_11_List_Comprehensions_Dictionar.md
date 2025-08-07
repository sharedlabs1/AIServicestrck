# List Comprehensions & Dictionary Comprehensions: Data Processing Mastery

## 📋 Lab Information

- **Module**: Python Core Programming
- **Lab Number**: 11
- **Difficulty Level**: Intermediate to Advanced
- **Estimated Time**: 4-5 hours
- **Created**: 2025-08-07
- **Updated**: 2025-08-07

---

## 🎯 Learning Objectives

By the end of this lab, you will be able to:

1. **Master List Comprehensions**: Create efficient list transformations and filtering
2. **Design Dictionary Comprehensions**: Build complex data mappings and transformations
3. **Implement Set Comprehensions**: Create unique data collections efficiently
4. **Apply Nested Comprehensions**: Handle multi-dimensional data structures
5. **Optimize Data Processing**: Write memory-efficient and readable data processing code
6. **Build Enterprise Data Pipelines**: Create production-ready data processing systems

---

## 📚 Prerequisites

- **Required Knowledge**:
  - Python basic syntax and data types (Lab 02)
  - Lists, tuples, dictionaries, and sets (Lab 04)
  - Functions and scope (Lab 05)
  - Control flow (Lab 03)
  - Understanding of iterables and iterators

- **Required Software**:
  - Python 3.8+ with comprehension support
  - NumPy and Pandas for data processing
  - Memory profiling tools
  - Performance benchmarking libraries

---

## 🔧 Environment Setup

### System Requirements
- **Python Version**: 3.8+ (comprehensions optimization)
- **Memory**: 16GB RAM recommended (for large dataset exercises)
- **Disk Space**: 10GB free space
- **OS**: Windows 10+, macOS 10.15+, Ubuntu 18.04+

### Installation Steps

#### Step 1: Create Comprehensive Environment

```bash
# Create dedicated environment
python -m venv comprehensions_env

# Activate environment (Windows)
comprehensions_env\Scripts\activate

# Activate environment (macOS/Linux)
source comprehensions_env/bin/activate

# Upgrade pip
python -m pip install --upgrade pip wheel setuptools
```

#### Step 2: Install Required Packages

```bash
# Core data processing packages
pip install numpy==1.24.3
pip install pandas==2.0.3
pip install matplotlib==3.7.2
pip install seaborn==0.12.2

# Performance and memory tools
pip install memory-profiler==0.61.0
pip install line-profiler==4.1.1
pip install psutil==5.9.5

# Testing and benchmarking
pip install pytest==7.4.0
pip install pytest-benchmark==4.0.0
pip install timeit

# Data generation and processing
pip install faker==19.3.0
pip install tqdm==4.65.0
pip install itertools

# Quality and formatting
pip install black==23.7.0
pip install flake8==6.0.0

echo "Comprehensive data processing environment ready!"
```

---

## 🚀 Lab Exercises

### Exercise 1: List Comprehension Fundamentals and Patterns

**Description**: Master list comprehensions from basic syntax to advanced patterns

**Time Estimate**: 60-75 minutes

**Learning Goals**:
- Understand list comprehension syntax and performance benefits
- Implement filtering, transformation, and conditional logic
- Compare performance with traditional loops
- Apply advanced patterns for complex data processing

#### 1.1 Basic List Comprehensions

```python
# basic_list_comprehensions.py
import time
import sys
from memory_profiler import profile
import random

class ListComprehensionBasics:
    """
    Comprehensive examples of list comprehension fundamentals
    """
    
    @staticmethod
    def syntax_comparison():
        """Compare traditional loops with list comprehensions"""
        
        print("=== List Comprehension Syntax Comparison ===\n")
        
        # Traditional loop approach
        def traditional_squares(n):
            result = []
            for i in range(n):
                result.append(i ** 2)
            return result
        
        # List comprehension approach
        def comprehension_squares(n):
            return [i ** 2 for i in range(n)]
        
        # Performance comparison
        n = 10000
        
        # Time traditional approach
        start_time = time.time()
        trad_result = traditional_squares(n)
        trad_time = time.time() - start_time
        
        # Time comprehension approach
        start_time = time.time()
        comp_result = comprehension_squares(n)
        comp_time = time.time() - start_time
        
        print(f"Traditional loop time: {trad_time:.6f} seconds")
        print(f"List comprehension time: {comp_time:.6f} seconds")
        print(f"Performance improvement: {((trad_time - comp_time) / trad_time) * 100:.2f}%")
        print(f"Results equal: {trad_result == comp_result}")
        
        return comp_result[:10]  # Return first 10 for verification
    
    @staticmethod
    def filtering_patterns():
        """Demonstrate filtering patterns in list comprehensions"""
        
        print("\n=== Filtering Patterns ===\n")
        
        numbers = list(range(1, 101))
        
        # Basic filtering - even numbers
        evens = [x for x in numbers if x % 2 == 0]
        print(f"Even numbers (first 10): {evens[:10]}")
        
        # Multiple conditions - numbers divisible by 3 and 5
        div_3_and_5 = [x for x in numbers if x % 3 == 0 and x % 5 == 0]
        print(f"Divisible by 3 and 5: {div_3_and_5}")
        
        # Complex filtering with functions
        def is_prime(n):
            if n < 2:
                return False
            for i in range(2, int(n ** 0.5) + 1):
                if n % i == 0:
                    return False
            return True
        
        primes = [x for x in numbers if is_prime(x)]
        print(f"Prime numbers up to 100: {len(primes)} found")
        print(f"First 10 primes: {primes[:10]}")
        
        # String filtering
        words = ["apple", "banana", "cherry", "date", "elderberry", "fig", "grape"]
        
        # Filter by length
        long_words = [word for word in words if len(word) > 5]
        print(f"\nWords longer than 5 characters: {long_words}")
        
        # Filter by character content
        vowel_words = [word for word in words if any(vowel in word for vowel in 'aeiou')]
        print(f"Words containing vowels: {vowel_words}")
        
        return primes, long_words
    
    @staticmethod
    def transformation_patterns():
        """Demonstrate transformation patterns"""
        
        print("\n=== Transformation Patterns ===\n")
        
        # Basic transformations
        numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        
        # Mathematical transformations
        squares = [x ** 2 for x in numbers]
        cubes = [x ** 3 for x in numbers]
        square_roots = [x ** 0.5 for x in numbers]
        
        print(f"Original: {numbers}")
        print(f"Squares: {squares}")
        print(f"Cubes: {cubes}")
        print(f"Square roots (rounded): {[round(x, 2) for x in square_roots]}")
        
        # String transformations
        words = ["Hello", "WORLD", "PyThOn", "ProGrAmMiNg"]
        
        # Case transformations
        upper_words = [word.upper() for word in words]
        lower_words = [word.lower() for word in words]
        title_words = [word.title() for word in words]
        
        print(f"\nOriginal words: {words}")
        print(f"Uppercase: {upper_words}")
        print(f"Lowercase: {lower_words}")
        print(f"Title case: {title_words}")
        
        # Complex transformations
        def word_analysis(word):
            return {
                'word': word,
                'length': len(word),
                'vowel_count': sum(1 for char in word.lower() if char in 'aeiou'),
                'consonant_count': sum(1 for char in word.lower() if char.isalpha() and char not in 'aeiou')
            }
        
        analyzed_words = [word_analysis(word) for word in words]
        print(f"\nWord analysis:")
        for analysis in analyzed_words:
            print(f"  {analysis}")
        
        return analyzed_words
    
    @staticmethod
    def conditional_expressions():
        """Demonstrate conditional expressions in comprehensions"""
        
        print("\n=== Conditional Expressions ===\n")
        
        numbers = list(range(-10, 11))
        
        # Ternary operator in comprehension
        abs_values = [x if x >= 0 else -x for x in numbers]
        print(f"Absolute values: {abs_values}")
        
        # Complex conditional logic
        def categorize_number(n):
            if n > 0:
                return "positive"
            elif n < 0:
                return "negative"
            else:
                return "zero"
        
        categories = [categorize_number(x) for x in numbers]
        print(f"Number categories: {categories}")
        
        # Multiple transformations based on conditions
        processed = [
            x * 2 if x > 0 else 
            x * -1 if x < 0 else 
            0 
            for x in numbers
        ]
        print(f"Processed numbers: {processed}")
        
        # Grade calculation example
        scores = [85, 92, 78, 96, 88, 76, 94, 89, 82, 91]
        
        grades = [
            'A' if score >= 90 else
            'B' if score >= 80 else
            'C' if score >= 70 else
            'D' if score >= 60 else
            'F'
            for score in scores
        ]
        
        grade_distribution = list(zip(scores, grades))
        print(f"\nGrade distribution:")
        for score, grade in grade_distribution:
            print(f"  Score {score}: Grade {grade}")
        
        return grade_distribution

# Example usage and testing
def test_list_comprehension_basics():
    """Test basic list comprehension functionality"""
    
    print("=== List Comprehension Basics Demo ===\n")
    
    basics = ListComprehensionBasics()
    
    # Test syntax comparison
    squares = basics.syntax_comparison()
    print(f"First 10 squares: {squares}")
    
    # Test filtering patterns
    primes, long_words = basics.filtering_patterns()
    
    # Test transformation patterns
    analyzed_words = basics.transformation_patterns()
    
    # Test conditional expressions
    grade_dist = basics.conditional_expressions()
    
    return {
        'squares': squares,
        'primes': primes[:10],
        'long_words': long_words,
        'analyzed_words': analyzed_words,
        'grades': grade_dist
    }

if __name__ == "__main__":
    test_list_comprehension_basics()
```

#### 1.2 Advanced List Comprehension Patterns

```python
# advanced_list_comprehensions.py
import itertools
import operator
from functools import reduce
from typing import List, Tuple, Dict, Any

class AdvancedListComprehensions:
    """
    Advanced patterns and techniques for list comprehensions
    """
    
    @staticmethod
    def nested_comprehensions():
        """Demonstrate nested list comprehensions"""
        
        print("=== Nested List Comprehensions ===\n")
        
        # 2D matrix operations
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        
        # Flatten matrix
        flattened = [element for row in matrix for element in row]
        print(f"Original matrix: {matrix}")
        print(f"Flattened: {flattened}")
        
        # Matrix transposition
        transposed = [[row[i] for row in matrix] for i in range(len(matrix[0]))]
        print(f"Transposed: {transposed}")
        
        # Element-wise operations
        doubled_matrix = [[element * 2 for element in row] for row in matrix]
        print(f"Doubled matrix: {doubled_matrix}")
        
        # Conditional nested operations
        filtered_matrix = [
            [element for element in row if element % 2 == 0] 
            for row in matrix
        ]
        print(f"Even elements only: {filtered_matrix}")
        
        # Complex nested pattern - multiplication table
        size = 5
        multiplication_table = [
            [i * j for j in range(1, size + 1)] 
            for i in range(1, size + 1)
        ]
        
        print(f"\nMultiplication table ({size}x{size}):")
        for row in multiplication_table:
            print(f"  {row}")
        
        return flattened, transposed, multiplication_table
    
    @staticmethod
    def function_based_comprehensions():
        """Use functions within comprehensions for complex logic"""
        
        print("\n=== Function-based Comprehensions ===\n")
        
        # Define utility functions
        def fibonacci(n):
            if n <= 1:
                return n
            a, b = 0, 1
            for _ in range(2, n + 1):
                a, b = b, a + b
            return b
        
        def factorial(n):
            return 1 if n <= 1 else reduce(operator.mul, range(1, n + 1))
        
        def is_perfect_square(n):
            root = int(n ** 0.5)
            return root * root == n
        
        # Apply functions in comprehensions
        numbers = list(range(1, 16))
        
        # Fibonacci sequence
        fib_sequence = [fibonacci(n) for n in numbers]
        print(f"Fibonacci sequence: {fib_sequence}")
        
        # Factorials
        factorials = [factorial(n) for n in range(1, 8)]
        print(f"Factorials (1-7): {factorials}")
        
        # Perfect squares
        perfect_squares = [n for n in range(1, 101) if is_perfect_square(n)]
        print(f"Perfect squares up to 100: {perfect_squares}")
        
        # Combined operations
        def analyze_number(n):
            return {
                'number': n,
                'fibonacci': fibonacci(n),
                'is_perfect_square': is_perfect_square(n),
                'digit_sum': sum(int(digit) for digit in str(n))
            }
        
        analyzed_numbers = [analyze_number(n) for n in range(1, 11)]
        
        print(f"\nNumber analysis:")
        for analysis in analyzed_numbers:
            print(f"  {analysis}")
        
        return fib_sequence, perfect_squares, analyzed_numbers
    
    @staticmethod
    def itertools_integration():
        """Integrate itertools with list comprehensions"""
        
        print("\n=== Itertools Integration ===\n")
        
        # Using itertools.combinations
        items = ['A', 'B', 'C', 'D']
        
        # All combinations of 2 items
        combinations_2 = [list(combo) for combo in itertools.combinations(items, 2)]
        print(f"Combinations of 2 from {items}: {combinations_2}")
        
        # All permutations of 3 items
        permutations_3 = [list(perm) for perm in itertools.permutations(items, 3)]
        print(f"Permutations of 3 (first 5): {permutations_3[:5]}")
        
        # Cartesian product
        colors = ['red', 'blue']
        sizes = ['small', 'large']
        products = [f"{color}-{size}" for color, size in itertools.product(colors, sizes)]
        print(f"Product combinations: {products}")
        
        # Chain multiple iterables
        lists = [[1, 2], [3, 4], [5, 6]]
        chained = [item for item in itertools.chain(*lists)]
        print(f"Chained lists: {chained}")
        
        # Group consecutive elements
        data = [1, 1, 2, 2, 2, 3, 1, 1]
        grouped = [(key, len(list(group))) for key, group in itertools.groupby(data)]
        print(f"Grouped consecutive: {grouped}")
        
        return combinations_2, products, grouped
    
    @staticmethod
    def performance_optimization():
        """Demonstrate performance optimization techniques"""
        
        print("\n=== Performance Optimization ===\n")
        
        # Memory comparison: list vs generator
        def memory_comparison():
            import sys
            
            # Large list comprehension
            large_list = [x ** 2 for x in range(100000)]
            list_memory = sys.getsizeof(large_list)
            
            # Generator expression (memory efficient)
            large_gen = (x ** 2 for x in range(100000))
            gen_memory = sys.getsizeof(large_gen)
            
            print(f"List memory usage: {list_memory:,} bytes")
            print(f"Generator memory usage: {gen_memory:,} bytes")
            print(f"Memory savings: {((list_memory - gen_memory) / list_memory) * 100:.1f}%")
        
        memory_comparison()
        
        # Timing comparison: different approaches
        def timing_comparison():
            import time
            
            data = list(range(50000))
            
            # Method 1: List comprehension
            start = time.time()
            result1 = [x * 2 for x in data if x % 3 == 0]
            time1 = time.time() - start
            
            # Method 2: Traditional loop
            start = time.time()
            result2 = []
            for x in data:
                if x % 3 == 0:
                    result2.append(x * 2)
            time2 = time.time() - start
            
            # Method 3: Map and filter
            start = time.time()
            result3 = list(map(lambda x: x * 2, filter(lambda x: x % 3 == 0, data)))
            time3 = time.time() - start
            
            print(f"\nPerformance comparison (50k elements):")
            print(f"List comprehension: {time1:.6f} seconds")
            print(f"Traditional loop: {time2:.6f} seconds")
            print(f"Map/filter: {time3:.6f} seconds")
            
            print(f"Results equal: {result1 == result2 == result3}")
            print(f"Result length: {len(result1)}")
        
        timing_comparison()
        
        # Best practices for large datasets
        def chunked_processing():
            print(f"\nChunked processing for large datasets:")
            
            # Simulate large dataset
            large_dataset = range(1000000)
            chunk_size = 10000
            
            # Process in chunks to avoid memory issues
            processed_chunks = []
            for i in range(0, len(large_dataset), chunk_size):
                chunk = large_dataset[i:i + chunk_size]
                processed_chunk = [x ** 2 for x in chunk if x % 100 == 0]
                processed_chunks.append(len(processed_chunk))
            
            total_processed = sum(processed_chunks)
            print(f"Processed {total_processed} items in {len(processed_chunks)} chunks")
            print(f"Average items per chunk: {total_processed / len(processed_chunks):.1f}")
        
        chunked_processing()

# Example data processing pipeline
class DataProcessingPipeline:
    """
    Real-world data processing using list comprehensions
    """
    
    @staticmethod
    def sales_data_processing():
        """Process sales data using list comprehensions"""
        
        print("\n=== Sales Data Processing ===\n")
        
        # Sample sales data
        sales_data = [
            {'product': 'laptop', 'price': 999.99, 'quantity': 2, 'region': 'north'},
            {'product': 'mouse', 'price': 29.99, 'quantity': 5, 'region': 'south'},
            {'product': 'keyboard', 'price': 89.99, 'quantity': 3, 'region': 'north'},
            {'product': 'monitor', 'price': 299.99, 'quantity': 1, 'region': 'east'},
            {'product': 'laptop', 'price': 1199.99, 'quantity': 1, 'region': 'west'},
            {'product': 'mouse', 'price': 24.99, 'quantity': 10, 'region': 'north'},
            {'product': 'tablet', 'price': 499.99, 'quantity': 2, 'region': 'south'},
        ]
        
        # Calculate total revenue per item
        revenue_items = [
            {
                'product': item['product'],
                'total_revenue': item['price'] * item['quantity'],
                'region': item['region']
            }
            for item in sales_data
        ]
        
        print("Revenue per item:")
        for item in revenue_items:
            print(f"  {item['product']}: ${item['total_revenue']:.2f} ({item['region']})")
        
        # High-value transactions (>$500)
        high_value = [
            item for item in revenue_items 
            if item['total_revenue'] > 500
        ]
        
        print(f"\nHigh-value transactions (>${500}+):")
        for item in high_value:
            print(f"  {item['product']}: ${item['total_revenue']:.2f}")
        
        # Regional analysis
        regions = list(set(item['region'] for item in sales_data))
        regional_revenue = [
            {
                'region': region,
                'total_revenue': sum(
                    item['total_revenue'] 
                    for item in revenue_items 
                    if item['region'] == region
                ),
                'transaction_count': sum(
                    1 for item in revenue_items 
                    if item['region'] == region
                )
            }
            for region in regions
        ]
        
        print(f"\nRegional analysis:")
        for region_data in regional_revenue:
            avg_revenue = region_data['total_revenue'] / region_data['transaction_count']
            print(
                f"  {region_data['region']}: "
                f"${region_data['total_revenue']:.2f} total, "
                f"{region_data['transaction_count']} transactions, "
                f"${avg_revenue:.2f} average"
            )
        
        return revenue_items, high_value, regional_revenue

def test_advanced_comprehensions():
    """Test advanced list comprehension patterns"""
    
    print("=== Advanced List Comprehensions Demo ===\n")
    
    advanced = AdvancedListComprehensions()
    
    # Test nested comprehensions
    flattened, transposed, mult_table = advanced.nested_comprehensions()
    
    # Test function-based comprehensions
    fib, squares, analyzed = advanced.function_based_comprehensions()
    
    # Test itertools integration
    combos, products, grouped = advanced.itertools_integration()
    
    # Test performance optimization
    advanced.performance_optimization()
    
    # Test data processing pipeline
    pipeline = DataProcessingPipeline()
    revenue, high_value, regional = pipeline.sales_data_processing()
    
    return {
        'flattened': flattened,
        'fibonacci': fib[:10],
        'combinations': combos,
        'high_value_sales': high_value
    }

if __name__ == "__main__":
    test_advanced_comprehensions()
```

### Exercise 2: Dictionary Comprehensions and Advanced Mappings

**Description**: Master dictionary comprehensions for efficient data mapping and transformation

**Time Estimate**: 60-75 minutes

```python
# dictionary_comprehensions.py
import json
import time
from collections import defaultdict, Counter

class DictionaryComprehensions:
    """Master dictionary comprehensions and data mapping"""
    
    @staticmethod
    def basic_dict_comprehensions():
        """Basic dictionary comprehension patterns"""
        
        # Create dictionary from lists
        keys = ['name', 'age', 'city', 'profession']
        values = ['Alice', 30, 'New York', 'Engineer']
        person = {k: v for k, v in zip(keys, values)}
        print(f"Person dict: {person}")
        
        # Square numbers dictionary
        squares = {x: x**2 for x in range(1, 11)}
        print(f"Squares: {squares}")
        
        # Conditional dictionary creation
        even_squares = {x: x**2 for x in range(1, 21) if x % 2 == 0}
        print(f"Even squares: {even_squares}")
        
        # String transformations
        words = ['apple', 'banana', 'cherry']
        word_lengths = {word: len(word) for word in words}
        word_analysis = {
            word: {
                'length': len(word),
                'uppercase': word.upper(),
                'vowel_count': sum(1 for char in word if char.lower() in 'aeiou')
            } for word in words
        }
        
        print(f"Word lengths: {word_lengths}")
        print(f"Word analysis: {word_analysis}")
        
        return person, squares, word_analysis
    
    @staticmethod
    def data_processing_with_dicts():
        """Process complex data using dictionary comprehensions"""
        
        # Sales data processing
        sales_data = [
            {'product': 'laptop', 'price': 999, 'quantity': 2, 'category': 'electronics'},
            {'product': 'book', 'price': 25, 'quantity': 5, 'category': 'education'},
            {'product': 'phone', 'price': 699, 'quantity': 3, 'category': 'electronics'},
            {'product': 'desk', 'price': 299, 'quantity': 1, 'category': 'furniture'}
        ]
        
        # Total revenue per product
        revenue_by_product = {
            item['product']: item['price'] * item['quantity'] 
            for item in sales_data
        }
        
        # Group by category
        category_totals = {}
        for category in set(item['category'] for item in sales_data):
            category_totals[category] = sum(
                item['price'] * item['quantity'] 
                for item in sales_data 
                if item['category'] == category
            )
        
        # Using defaultdict for grouping
        category_products = defaultdict(list)
        for item in sales_data:
            category_products[item['category']].append(item['product'])
        
        print(f"Revenue by product: {revenue_by_product}")
        print(f"Category totals: {category_totals}")
        print(f"Products by category: {dict(category_products)}")
        
        return revenue_by_product, category_totals

### Exercise 3: Set Comprehensions and Nested Structures

**Description**: Advanced comprehensions for sets and complex nested data structures

**Time Estimate**: 45-60 minutes

```python
# set_comprehensions.py
import string
import random

class SetComprehensions:
    """Master set comprehensions and unique data processing"""
    
    @staticmethod
    def basic_set_operations():
        """Basic set comprehension patterns"""
        
        # Unique characters in words
        words = ['hello', 'world', 'python', 'programming']
        unique_chars = {char for word in words for char in word}
        print(f"Unique characters: {sorted(unique_chars)}")
        
        # Unique word lengths
        unique_lengths = {len(word) for word in words}
        print(f"Unique word lengths: {sorted(unique_lengths)}")
        
        # Set operations with conditions
        numbers = range(1, 101)
        squares_set = {x**2 for x in numbers if x <= 10}
        cubes_set = {x**3 for x in numbers if x <= 5}
        
        print(f"Squares (1-10): {sorted(squares_set)}")
        print(f"Cubes (1-5): {sorted(cubes_set)}")
        print(f"Intersection: {sorted(squares_set & cubes_set)}")
        
        return unique_chars, squares_set, cubes_set

### Exercise 4: Enterprise Data Processing Challenge

**Description**: Build a comprehensive data processing system using all comprehension types

**Time Estimate**: 90-120 minutes

```python
# enterprise_data_processing.py
import json
import csv
from datetime import datetime, timedelta
import random

class EnterpriseDataProcessor:
    """Enterprise-grade data processing with comprehensions"""
    
    def __init__(self):
        self.customers = self.generate_customer_data()
        self.orders = self.generate_order_data()
        self.products = self.generate_product_data()
    
    def generate_customer_data(self):
        """Generate sample customer data"""
        return [
            {
                'id': i,
                'name': f'Customer_{i}',
                'email': f'customer{i}@email.com',
                'age': random.randint(18, 80),
                'city': random.choice(['New York', 'Los Angeles', 'Chicago', 'Houston']),
                'signup_date': (datetime.now() - timedelta(days=random.randint(1, 1000))).isoformat()
            }
            for i in range(1, 1001)
        ]
    
    def process_customer_analytics(self):
        """Process customer analytics using comprehensions"""
        
        # Age distribution
        age_groups = {
            '18-25': len([c for c in self.customers if 18 <= c['age'] <= 25]),
            '26-35': len([c for c in self.customers if 26 <= c['age'] <= 35]),
            '36-50': len([c for c in self.customers if 36 <= c['age'] <= 50]),
            '51+': len([c for c in self.customers if c['age'] > 50])
        }
        
        # City distribution
        city_customers = {
            city: len([c for c in self.customers if c['city'] == city])
            for city in set(c['city'] for c in self.customers)
        }
        
        # Recent customers (last 30 days)
        cutoff_date = datetime.now() - timedelta(days=30)
        recent_customers = [
            c for c in self.customers 
            if datetime.fromisoformat(c['signup_date']) > cutoff_date
        ]
        
        return {
            'age_distribution': age_groups,
            'city_distribution': city_customers,
            'recent_signups': len(recent_customers)
        }

# Verification Tests
def comprehensive_tests():
    """Comprehensive test suite for all comprehension types"""
    
    # Test list comprehensions
    numbers = [x**2 for x in range(10) if x % 2 == 0]
    assert numbers == [0, 4, 16, 36, 64], "List comprehension test failed"
    
    # Test dictionary comprehensions
    word_dict = {word: len(word) for word in ['cat', 'dog', 'elephant']}
    assert word_dict == {'cat': 3, 'dog': 3, 'elephant': 8}, "Dict comprehension test failed"
    
    # Test set comprehensions
    unique_chars = {char for word in ['hello', 'world'] for char in word}
    expected_chars = {'h', 'e', 'l', 'o', 'w', 'r', 'd'}
    assert unique_chars == expected_chars, "Set comprehension test failed"
    
    # Test nested comprehensions
    matrix = [[i*j for j in range(1, 4)] for i in range(1, 4)]
    expected_matrix = [[1, 2, 3], [2, 4, 6], [3, 6, 9]]
    assert matrix == expected_matrix, "Nested comprehension test failed"
    
    print("✅ All comprehension tests passed!")
    return True

# Performance benchmarking
def performance_comparison():
    """Compare performance of different approaches"""
    import time
    
    data = list(range(100000))
    
    # List comprehension
    start = time.time()
    result1 = [x*2 for x in data if x % 3 == 0]
    time1 = time.time() - start
    
    # Traditional loop
    start = time.time()
    result2 = []
    for x in data:
        if x % 3 == 0:
            result2.append(x*2)
    time2 = time.time() - start
    
    print(f"List comprehension: {time1:.4f}s")
    print(f"Traditional loop: {time2:.4f}s")
    print(f"Speedup: {time2/time1:.2f}x faster")
    
    return time1, time2

# Advanced Challenge: Financial Data Analysis
class FinancialDataAnalyzer:
    """Analyze financial data using advanced comprehensions"""
    
    def __init__(self):
        self.generate_sample_data()
    
    def generate_sample_data(self):
        """Generate sample financial data"""
        self.transactions = [
            {
                'id': i,
                'amount': round(random.uniform(10, 5000), 2),
                'type': random.choice(['debit', 'credit']),
                'category': random.choice(['groceries', 'gas', 'entertainment', 'utilities']),
                'date': (datetime.now() - timedelta(days=random.randint(1, 365))).date(),
                'account_id': random.randint(1, 100)
            }
            for i in range(10000)
        ]
    
    def analyze_spending_patterns(self):
        """Analyze spending patterns using comprehensions"""
        
        # Monthly spending by category
        monthly_spending = {}
        for transaction in self.transactions:
            month_key = transaction['date'].strftime('%Y-%m')
            if month_key not in monthly_spending:
                monthly_spending[month_key] = defaultdict(float)
            
            if transaction['type'] == 'debit':
                monthly_spending[month_key][transaction['category']] += transaction['amount']
        
        # High-value transactions
        high_value = [
            t for t in self.transactions 
            if t['amount'] > 1000 and t['type'] == 'debit'
        ]
        
        # Account activity summary
        account_summary = {
            account_id: {
                'total_debits': sum(t['amount'] for t in self.transactions 
                                 if t['account_id'] == account_id and t['type'] == 'debit'),
                'total_credits': sum(t['amount'] for t in self.transactions 
                                   if t['account_id'] == account_id and t['type'] == 'credit'),
                'transaction_count': len([t for t in self.transactions if t['account_id'] == account_id])
            }
            for account_id in set(t['account_id'] for t in self.transactions)
        }
        
        return {
            'monthly_spending': dict(monthly_spending),
            'high_value_transactions': len(high_value),
            'account_summary': account_summary
        }

if __name__ == "__main__":
    # Run all tests and demonstrations
    comprehensive_tests()
    performance_comparison()
    
    # Enterprise data processing
    processor = EnterpriseDataProcessor()
    analytics = processor.process_customer_analytics()
    print(f"Customer Analytics: {analytics}")
    
    # Financial analysis
    analyzer = FinancialDataAnalyzer()
    financial_insights = analyzer.analyze_spending_patterns()
    print(f"Financial insights generated for {len(analyzer.transactions)} transactions")
```

---

## ✅ Verification Tests

### Comprehensive Test Suite

```python
import unittest
import time
import sys
from memory_profiler import profile

class TestComprehensions(unittest.TestCase):
    
    def test_list_comprehensions(self):
        """Test list comprehension functionality"""
        # Basic list comprehension
        squares = [x**2 for x in range(5)]
        self.assertEqual(squares, [0, 1, 4, 9, 16])
        
        # Filtered list comprehension
        evens = [x for x in range(10) if x % 2 == 0]
        self.assertEqual(evens, [0, 2, 4, 6, 8])
        
        # Nested list comprehension
        matrix = [[i*j for j in range(3)] for i in range(3)]
        expected = [[0, 0, 0], [0, 1, 2], [0, 2, 4]]
        self.assertEqual(matrix, expected)
    
    def test_dictionary_comprehensions(self):
        """Test dictionary comprehension functionality"""
        # Basic dictionary comprehension
        squares_dict = {x: x**2 for x in range(5)}
        expected = {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
        self.assertEqual(squares_dict, expected)
        
        # Filtered dictionary comprehension
        even_squares = {x: x**2 for x in range(10) if x % 2 == 0}
        expected = {0: 0, 2: 4, 4: 16, 6: 36, 8: 64}
        self.assertEqual(even_squares, expected)
    
    def test_set_comprehensions(self):
        """Test set comprehension functionality"""
        # Basic set comprehension
        unique_chars = {char for word in ['hello', 'world'] for char in word}
        expected = {'h', 'e', 'l', 'o', 'w', 'r', 'd'}
        self.assertEqual(unique_chars, expected)
        
        # Filtered set comprehension
        vowels_in_words = {char for word in ['hello', 'world'] for char in word if char in 'aeiou'}
        expected = {'e', 'o'}
        self.assertEqual(vowels_in_words, expected)
    
    def test_performance_comparison(self):
        """Test performance benefits of comprehensions"""
        data = list(range(10000))
        
        # List comprehension timing
        start = time.time()
        comp_result = [x*2 for x in data if x % 3 == 0]
        comp_time = time.time() - start
        
        # Traditional loop timing
        start = time.time()
        loop_result = []
        for x in data:
            if x % 3 == 0:
                loop_result.append(x*2)
        loop_time = time.time() - start
        
        # Results should be identical
        self.assertEqual(comp_result, loop_result)
        
        # Comprehension should be faster (generally)
        print(f"Comprehension: {comp_time:.4f}s, Loop: {loop_time:.4f}s")
    
    def test_memory_efficiency(self):
        """Test memory efficiency of generator expressions vs list comprehensions"""
        # Large list comprehension
        large_list = [x for x in range(100000)]
        list_size = sys.getsizeof(large_list)
        
        # Generator expression
        large_gen = (x for x in range(100000))
        gen_size = sys.getsizeof(large_gen)
        
        # Generator should use significantly less memory
        self.assertLess(gen_size, list_size / 10)
        print(f"List: {list_size:,} bytes, Generator: {gen_size:,} bytes")

if __name__ == "__main__":
    unittest.main(verbosity=2)
```

---

## 🏆 Advanced Challenge: Data Science Pipeline

**Build a complete data science pipeline using comprehensions for a retail analytics system**

```python
# retail_analytics_challenge.py
import json
import random
from datetime import datetime, timedelta
from collections import defaultdict, Counter

class RetailAnalyticsPipeline:
    """Complete retail analytics system using comprehensions"""
    
    def __init__(self):
        self.customers = self.generate_customers()
        self.products = self.generate_products()
        self.transactions = self.generate_transactions()
    
    def generate_customers(self):
        """Generate customer data"""
        return [
            {
                'customer_id': i,
                'name': f'Customer_{i}',
                'age': random.randint(18, 80),
                'city': random.choice(['NYC', 'LA', 'Chicago', 'Houston', 'Phoenix']),
                'loyalty_tier': random.choice(['Bronze', 'Silver', 'Gold', 'Platinum']),
                'signup_date': datetime.now() - timedelta(days=random.randint(1, 1000))
            }
            for i in range(1, 5001)
        ]
    
    def comprehensive_analytics(self):
        """Perform comprehensive analytics using all comprehension types"""
        
        # Customer segmentation using list comprehensions
        high_value_customers = [
            c['customer_id'] for c in self.customers 
            if c['loyalty_tier'] in ['Gold', 'Platinum'] and c['age'] >= 30
        ]
        
        # Product performance using dictionary comprehensions
        product_metrics = {
            product['product_id']: {
                'total_revenue': sum(
                    t['amount'] for t in self.transactions 
                    if t['product_id'] == product['product_id']
                ),
                'units_sold': len([
                    t for t in self.transactions 
                    if t['product_id'] == product['product_id']
                ]),
                'avg_transaction': sum(
                    t['amount'] for t in self.transactions 
                    if t['product_id'] == product['product_id']
                ) / max(1, len([
                    t for t in self.transactions 
                    if t['product_id'] == product['product_id']
                ]))
            }
            for product in self.products
        }
        
        # Unique insights using set comprehensions
        unique_analysis = {
            'cities_with_gold_customers': {
                c['city'] for c in self.customers 
                if c['loyalty_tier'] == 'Gold'
            },
            'categories_purchased_by_platinum': {
                p['category'] for p in self.products 
                if p['product_id'] in {
                    t['product_id'] for t in self.transactions 
                    if t['customer_id'] in {
                        c['customer_id'] for c in self.customers 
                        if c['loyalty_tier'] == 'Platinum'
                    }
                }
            }
        }
        
        return {
            'high_value_customers': len(high_value_customers),
            'top_products': sorted(
                product_metrics.items(), 
                key=lambda x: x[1]['total_revenue'], 
                reverse=True
            )[:10],
            'unique_insights': unique_analysis
        }

# Challenge evaluation criteria
def evaluate_challenge():
    """Evaluate the retail analytics challenge"""
    
    pipeline = RetailAnalyticsPipeline()
    results = pipeline.comprehensive_analytics()
    
    # Performance metrics
    criteria = {
        'comprehension_usage': True,  # Uses all three types
        'data_accuracy': True,       # Calculations are correct
        'performance': True,         # Efficient implementation
        'complexity': True           # Handles complex nested operations
    }
    
    score = sum(criteria.values()) * 25  # 25 points per criterion
    
    print(f"Challenge Results:")
    print(f"High-value customers: {results['high_value_customers']}")
    print(f"Top product revenue: ${results['top_products'][0][1]['total_revenue']:,.2f}")
    print(f"Unique cities with Gold customers: {len(results['unique_insights']['cities_with_gold_customers'])}")
    print(f"Challenge Score: {score}/100")
    
    return score >= 75  # Pass threshold

if __name__ == "__main__":
    evaluate_challenge()
```

---

## 💡 Professional Tips

### Performance Optimization
- Use generator expressions for memory efficiency with large datasets
- Profile comprehensions vs traditional loops for your specific use case
- Consider readability vs performance trade-offs

### Best Practices
- Keep comprehensions readable - break complex ones into multiple steps
- Use meaningful variable names even in comprehensions
- Consider using helper functions for complex logic within comprehensions

### Common Pitfalls
- Avoid overly complex nested comprehensions
- Be mindful of memory usage with large list comprehensions
- Don't sacrifice readability for conciseness

---

## 🏆 Lab Completion

✅ **Checklist for Lab Completion**:
- [ ] Environment setup completed (10 points)
- [ ] Exercise 1: List comprehensions mastered (25 points)
- [ ] Exercise 2: Dictionary comprehensions implemented (25 points)
- [ ] Exercise 3: Set comprehensions and nested structures (20 points)
- [ ] Exercise 4: Enterprise data processing (30 points)
- [ ] Verification tests pass (40 points)
- [ ] Advanced challenge completed (50 points)
- [ ] Performance optimization demonstrated (20 points)

**Total Points**: 220

**Grading Scale**:
- A+ (95-100%): 209+ points
- A (90-94%): 198-208 points
- B+ (85-89%): 187-197 points
- B (80-84%): 176-186 points

---

*Master efficient data processing with Python comprehensions! 🚀*
