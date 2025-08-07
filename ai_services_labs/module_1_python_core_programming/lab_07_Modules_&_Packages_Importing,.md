# Lab 07: Modules & Packages - Code Organization and Reusability

## 📋 Lab Information

- **Module**: Python Core Programming
- **Lab Number**: 7
- **Difficulty Level**: Intermediate
- **Estimated Time**: 3-4 hours
- **Created**: 2025-08-06
- **Enhanced**: Comprehensive modules and packages curriculum with real-world applications

---

## 🎯 Learning Objectives

By the end of this lab, you will be able to:

1. **Master Import Systems**: Understand different import statements, relative vs absolute imports, and import optimization
2. **Create Custom Modules**: Build reusable code modules with proper structure and documentation
3. **Design Package Architecture**: Organize code into logical packages with proper hierarchy
4. **Utilize Standard Library**: Effectively use Python's extensive standard library modules
5. **Handle Module Discovery**: Understand Python's module search path and sys.path manipulation
6. **Implement Namespace Packages**: Create and manage namespace packages for large projects
7. **Master Package Distribution**: Create installable packages with setup.py and modern tools
8. **Apply Real-World Patterns**: Implement enterprise-level module and package architectures

---

## 📚 Prerequisites

- **Required Knowledge**: 
  - Python basic syntax and variables (Lab 02)
  - Control flow structures (Lab 03)
  - Data structures (Lab 04)
  - Functions and scope (Lab 05)
  - Object-oriented programming (Lab 06)
- **Technical Setup**: Python 3.8+, text editor or IDE
- **Recommended Reading**: Python Module and Package documentation

---

## 🔧 Environment Setup

### System Requirements
- **Python Version**: 3.8+ (for advanced import features)
- **Memory**: 8GB RAM recommended
- **Disk Space**: 10GB free space (for package examples)
- **OS**: Windows 10+, macOS 10.15+, Ubuntu 18.04+

### Installation Steps

#### Step 1: Python Environment Setup

```bash
# Verify Python installation and version
python --version

# Create dedicated virtual environment for modules lab
python -m venv modules_lab_env

# Activate virtual environment
# Windows:
modules_lab_env\Scripts\activate
# macOS/Linux:
source modules_lab_env/bin/activate

# Verify activation
which python  # Should point to virtual environment
```

#### Step 2: Install Development Dependencies

```bash
# Update pip to latest version
python -m pip install --upgrade pip

# Install core packages for module development
pip install wheel setuptools twine

# Install development and testing tools
pip install pytest pytest-cov black flake8 mypy
pip install sphinx sphinx-rtd-theme  # Documentation tools

# Install common third-party packages for examples
pip install requests numpy pandas matplotlib
pip install SQLAlchemy psycopg2-binary python-dotenv

# Install package development tools
pip install build check-manifest
```

#### Step 3: Create Lab Directory Structure

```bash
# Create comprehensive directory structure for lab
mkdir -p lab07_modules_packages/{
    custom_modules,
    package_examples,
    standard_library_demos,
    namespace_packages,
    distribution_examples,
    enterprise_project
}

# Navigate to lab directory
cd lab07_modules_packages
```

---

## 🚀 Lab Exercises

### Exercise 1: Understanding Import Systems and Module Basics

**Objective**: Master different import statements and understand Python's module system
**Time Estimate**: 45 minutes
**Difficulty**: Beginner to Intermediate

#### Part A: Basic Import Mechanisms

Create a simple module to understand import fundamentals:

```python
# File: custom_modules/math_utils.py
"""
Custom mathematics utility module demonstrating basic module structure.

This module provides common mathematical operations and demonstrates
proper module documentation and organization.

Author: Student Name
Date: 2025-08-06
Version: 1.0
"""

import math
from typing import Union, List, Tuple

# Module-level constants
PI = 3.14159265359
E = 2.71828182846

# Module-level variable for demonstration
calculation_count = 0

def add(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """
    Add two numbers and track calculation count.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        Sum of a and b
        
    Examples:
        >>> add(5, 3)
        8
        >>> add(2.5, 3.7)
        6.2
    """
    global calculation_count
    calculation_count += 1
    return a + b

def multiply(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Multiply two numbers."""
    global calculation_count
    calculation_count += 1
    return a * b

def power(base: Union[int, float], exponent: Union[int, float]) -> Union[int, float]:
    """Calculate base raised to exponent power."""
    global calculation_count
    calculation_count += 1
    return base ** exponent

def factorial(n: int) -> int:
    """
    Calculate factorial of a number using iterative approach.
    
    Args:
        n: Non-negative integer
        
    Returns:
        Factorial of n
        
    Raises:
        ValueError: If n is negative
        TypeError: If n is not an integer
    """
    if not isinstance(n, int):
        raise TypeError("Factorial input must be an integer")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    
    global calculation_count
    calculation_count += 1
    
    if n <= 1:
        return 1
    
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def get_calculation_stats() -> dict:
    """Return statistics about module usage."""
    return {
        'total_calculations': calculation_count,
        'module_constants': {'PI': PI, 'E': E},
        'available_functions': ['add', 'multiply', 'power', 'factorial']
    }

def reset_calculation_count():
    """Reset the global calculation counter."""
    global calculation_count
    calculation_count = 0

# Private function (convention: starts with underscore)
def _internal_helper(x):
    """Internal helper function not intended for external use."""
    return x * 2

# Module initialization code
if __name__ == "__main__":
    # This code runs only when the module is executed directly
    print("Math Utils Module - Direct Execution")
    print(f"Testing add: {add(5, 3)}")
    print(f"Testing factorial: {factorial(5)}")
    print(f"Module stats: {get_calculation_stats()}")
```

Now create a demonstration script to explore different import methods:

```python
# File: custom_modules/import_demo.py
"""
Demonstration of different import methods and their implications.
"""

print("=== Python Import System Demonstration ===\n")

# Method 1: Import entire module
print("1. Import entire module:")
import math_utils
result1 = math_utils.add(10, 20)
print(f"math_utils.add(10, 20) = {result1}")
print(f"Module stats: {math_utils.get_calculation_stats()}\n")

# Method 2: Import with alias
print("2. Import with alias:")
import math_utils as mu
result2 = mu.multiply(5, 6)
print(f"mu.multiply(5, 6) = {result2}")

# Method 3: Import specific functions
print("\n3. Import specific functions:")
from math_utils import factorial, power
result3 = factorial(5)
result4 = power(2, 8)
print(f"factorial(5) = {result3}")
print(f"power(2, 8) = {result4}")

# Method 4: Import with aliases
print("\n4. Import with aliases:")
from math_utils import get_calculation_stats as stats, reset_calculation_count as reset
print(f"Before reset: {stats()}")
reset()
print(f"After reset: {stats()}")

# Method 5: Import all (generally not recommended)
print("\n5. Import all (use with caution):")
# Uncomment the following lines to see import * in action
# from math_utils import *
# print(f"Direct access to PI: {PI}")
# print(f"Direct access to add: {add(1, 2)}")

# Method 6: Conditional imports
print("\n6. Conditional imports:")
try:
    import numpy as np
    print("NumPy is available - using advanced math")
    advanced_array = np.array([1, 2, 3, 4, 5])
    print(f"NumPy array mean: {np.mean(advanced_array)}")
except ImportError:
    print("NumPy not available - using standard math")
    values = [1, 2, 3, 4, 5]
    mean = sum(values) / len(values)
    print(f"Standard mean calculation: {mean}")

# Method 7: Dynamic imports
print("\n7. Dynamic imports:")
import importlib

# Dynamic import of our module
dynamic_module = importlib.import_module('math_utils')
result7 = dynamic_module.add(100, 200)
print(f"Dynamic import result: {result7}")

# Reload module (useful for development)
importlib.reload(dynamic_module)
print("Module reloaded successfully")
```

#### Part B: Module Search Path and sys.path

Create a script to understand Python's module discovery mechanism:

```python
# File: custom_modules/module_path_demo.py
"""
Demonstration of Python's module search path and sys.path manipulation.
"""

import sys
import os
from pathlib import Path

def display_module_search_path():
    """Display current module search path."""
    print("=== Python Module Search Path ===")
    print("Python searches for modules in the following order:")
    
    for i, path in enumerate(sys.path, 1):
        print(f"{i:2d}. {path}")
        
        # Check if path exists and provide additional info
        if os.path.exists(path):
            if os.path.isfile(path):
                print(f"    → File (likely a .zip or .egg)")
            else:
                contents = os.listdir(path)
                python_files = [f for f in contents if f.endswith('.py')]
                packages = [d for d in contents if os.path.isdir(os.path.join(path, d)) 
                           and not d.startswith('.')]
                
                if python_files:
                    print(f"    → Directory with {len(python_files)} Python files")
                if packages:
                    print(f"    → Directory with {len(packages)} potential packages")
        else:
            print(f"    → Path does not exist")
    print()

def demonstrate_path_manipulation():
    """Show how to modify sys.path for custom module locations."""
    print("=== sys.path Manipulation ===")
    
    # Save original path
    original_path = sys.path.copy()
    print(f"Original sys.path length: {len(original_path)}")
    
    # Add custom path
    custom_path = str(Path.cwd() / "custom_libraries")
    if custom_path not in sys.path:
        sys.path.append(custom_path)
        print(f"Added custom path: {custom_path}")
    
    # Insert at beginning (higher priority)
    priority_path = str(Path.cwd() / "priority_modules")
    sys.path.insert(0, priority_path)
    print(f"Inserted priority path: {priority_path}")
    
    print(f"Modified sys.path length: {len(sys.path)}")
    print("\nFirst 5 paths after modification:")
    for i, path in enumerate(sys.path[:5], 1):
        print(f"{i}. {path}")
    
    # Restore original path
    sys.path = original_path
    print(f"\nRestored original path, length: {len(sys.path)}")

def find_module_location(module_name: str):
    """Find and display the location of a specific module."""
    print(f"=== Finding Module: {module_name} ===")
    
    try:
        # Import the module
        module = __import__(module_name)
        
        # Get module file location
        if hasattr(module, '__file__'):
            module_file = module.__file__
            print(f"Module file: {module_file}")
            
            # Get module directory
            module_dir = os.path.dirname(module_file)
            print(f"Module directory: {module_dir}")
            
            # Check if it's a package
            if os.path.basename(module_file) == '__init__.py':
                print(f"This is a package")
            else:
                print(f"This is a module")
                
        else:
            print(f"Built-in module (no file location)")
            
        # Show module search path index
        if hasattr(module, '__file__') and module.__file__:
            module_dir = os.path.dirname(module.__file__)
            for i, path in enumerate(sys.path):
                if os.path.exists(path) and os.path.commonpath([path, module_dir]) == path:
                    print(f"Found in sys.path[{i}]: {path}")
                    break
                    
    except ImportError as e:
        print(f"Module not found: {e}")
    print()

if __name__ == "__main__":
    display_module_search_path()
    demonstrate_path_manipulation()
    
    # Test with common modules
    test_modules = ['os', 'sys', 'math', 'json', 'datetime']
    for module in test_modules:
        find_module_location(module)
```

### Exercise 3: Building Package Hierarchies and Package Management

**Objective**: Create well-structured packages with proper initialization and subpackages
**Time Estimate**: 75 minutes
**Difficulty**: Intermediate to Advanced

#### Part A: Creating a Business Management Package

```python
# File: package_examples/business_mgmt/__init__.py
"""
Business Management Package

A comprehensive package for managing business operations including
employees, customers, inventory, and financial transactions.

Modules:
    employees: Employee management and HR operations
    customers: Customer relationship management
    inventory: Inventory tracking and management
    finance: Financial operations and reporting
    utils: Common utilities and helpers

Version: 2.0.0
Author: Business Systems Team
"""

# Package version and metadata
__version__ = "2.0.0"
__author__ = "Business Systems Team"
__email__ = "dev@business.com"

# Import key classes and functions at package level for easier access
from .employees import Employee, EmployeeManager
from .customers import Customer, CustomerManager
from .inventory import Product, InventoryManager
from .finance import Transaction, FinanceManager
from .utils import BusinessValidator, ReportGenerator

# Package-level constants
COMPANY_NAME = "Demo Business Corp"
COMPANY_FOUNDED = 2020
DEFAULT_CURRENCY = "USD"

# Package initialization logging
import logging

# Create package logger
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Add console handler if none exists
if not logger.handlers:
    handler = logging.StreamHandler()
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)

logger.info(f"Business Management Package v{__version__} initialized")

# Package-level functions
def get_package_info():
    """Return package information."""
    return {
        'name': 'business_mgmt',
        'version': __version__,
        'author': __author__,
        'company': COMPANY_NAME,
        'modules': ['employees', 'customers', 'inventory', 'finance', 'utils'],
        'key_classes': [
            'Employee', 'EmployeeManager',
            'Customer', 'CustomerManager', 
            'Product', 'InventoryManager',
            'Transaction', 'FinanceManager'
        ]
    }

def create_demo_data():
    """Create demonstration data for all modules."""
    logger.info("Creating demonstration data...")
    
    # Create sample employees
    emp_mgr = EmployeeManager()
    emp_mgr.add_employee("John Doe", "Manager", 75000)
    emp_mgr.add_employee("Jane Smith", "Developer", 65000)
    
    # Create sample customers
    cust_mgr = CustomerManager()
    cust_mgr.add_customer("Alice Johnson", "alice@email.com", "123-456-7890")
    cust_mgr.add_customer("Bob Wilson", "bob@email.com", "098-765-4321")
    
    # Create sample products
    inv_mgr = InventoryManager()
    inv_mgr.add_product("Laptop", 999.99, 50)
    inv_mgr.add_product("Mouse", 29.99, 200)
    
    # Create sample transactions
    fin_mgr = FinanceManager()
    fin_mgr.add_transaction("SALE", 999.99, "Laptop sale to Alice")
    fin_mgr.add_transaction("EXPENSE", 500.00, "Office supplies")
    
    logger.info("Demo data created successfully")
    
    return {
        'employees': emp_mgr,
        'customers': cust_mgr,
        'inventory': inv_mgr,
        'finance': fin_mgr
    }

# Package cleanup function
def cleanup():
    """Clean up package resources."""
    logger.info("Cleaning up Business Management Package resources")

# Register cleanup function to run at exit
import atexit
atexit.register(cleanup)
```

### Exercise 4: Advanced Standard Library Usage

**Objective**: Master advanced features of Python's standard library
**Time Estimate**: 60 minutes
**Difficulty**: Advanced

#### Part A: Collections and Data Structures

```python
# File: standard_library_demos/collections_demo.py
"""
Advanced collections and data structures demonstration using
collections, itertools, functools, and other standard library modules.
"""

from collections import (
    Counter, defaultdict, deque, namedtuple, 
    OrderedDict, ChainMap, UserDict, UserList
)
from collections.abc import Mapping, Sequence
import itertools
import functools
import operator
import heapq
import bisect
from typing import Any, Dict, List, Tuple, Iterator, Optional
import time
import random

# Named tuple examples
Employee = namedtuple('Employee', ['name', 'position', 'salary', 'department'])
Point = namedtuple('Point', ['x', 'y'])
Product = namedtuple('Product', ['id', 'name', 'price', 'category'])

class AdvancedCollectionsDemo:
    """Demonstration of advanced collections and data structures."""
    
    def __init__(self):
        """Initialize demo with sample data."""
        self.employees = [
            Employee("Alice Johnson", "Developer", 75000, "Engineering"),
            Employee("Bob Smith", "Manager", 85000, "Engineering"),
            Employee("Carol Davis", "Designer", 65000, "Design"),
            Employee("David Wilson", "Developer", 70000, "Engineering"),
            Employee("Eve Brown", "Manager", 90000, "Sales")
        ]
        
        self.sales_data = [
            Product(1, "Laptop", 999.99, "Electronics"),
            Product(2, "Mouse", 29.99, "Electronics"),
            Product(3, "Keyboard", 79.99, "Electronics"),
            Product(4, "Monitor", 299.99, "Electronics"),
            Product(5, "Desk", 199.99, "Furniture"),
            Product(6, "Chair", 149.99, "Furniture")
        ]
    
    def demonstrate_counter(self):
        """Demonstrate Counter usage for counting and frequency analysis."""
        print("=== Counter Demonstration ===")
        
        # Count departments
        departments = [emp.department for emp in self.employees]
        dept_counter = Counter(departments)
        print(f"Department counts: {dept_counter}")
        print(f"Most common department: {dept_counter.most_common(1)}")
        
        # Count word frequency in text
        text = "the quick brown fox jumps over the lazy dog the fox is quick"
        word_counter = Counter(text.split())
        print(f"\nWord frequency: {word_counter}")
        print(f"Top 3 words: {word_counter.most_common(3)}")
        
        # Counter arithmetic
        counter1 = Counter({'a': 3, 'b': 1})
        counter2 = Counter({'a': 1, 'b': 2, 'c': 1})
        print(f"\nCounter addition: {counter1 + counter2}")
        print(f"Counter subtraction: {counter1 - counter2}")
        print(f"Counter intersection: {counter1 & counter2}")
        print(f"Counter union: {counter1 | counter2}")
    
    def demonstrate_defaultdict(self):
        """Demonstrate defaultdict for automatic default values."""
        print("\n=== DefaultDict Demonstration ===")
        
        # Group employees by department
        by_department = defaultdict(list)
        for emp in self.employees:
            by_department[emp.department].append(emp.name)
        
        print("Employees by department:")
        for dept, names in by_department.items():
            print(f"  {dept}: {names}")
        
        # Nested defaultdict for 2D structure
        nested_dict = defaultdict(lambda: defaultdict(int))
        
        # Count products by category and price range
        for product in self.sales_data:
            price_range = "low" if product.price < 100 else "high"
            nested_dict[product.category][price_range] += 1
        
        print("\nProduct counts by category and price range:")
        for category, price_data in nested_dict.items():
            print(f"  {category}: {dict(price_data)}")
    
    def demonstrate_deque(self):
        """Demonstrate deque for efficient operations at both ends."""
        print("\n=== Deque Demonstration ===")
        
        # Create a rolling window of recent employees
        recent_hires = deque(maxlen=3)
        
        print("Adding employees to rolling window (max 3):")
        for emp in self.employees:
            recent_hires.append(emp.name)
            print(f"  Added {emp.name}, window: {list(recent_hires)}")
        
        # Use deque as a queue (FIFO)
        task_queue = deque(["task1", "task2", "task3"])
        print(f"\nTask queue: {list(task_queue)}")
        
        # Process tasks
        while task_queue:
            current_task = task_queue.popleft()
            print(f"Processing: {current_task}, remaining: {list(task_queue)}")
        
        # Use deque as a stack (LIFO)
        call_stack = deque(["main", "function_a", "function_b"])
        print(f"\nCall stack: {list(call_stack)}")
        
        # Pop from stack
        while call_stack:
            current_call = call_stack.pop()
            print(f"Returning from: {current_call}, stack: {list(call_stack)}")
    
    def demonstrate_chainmap(self):
        """Demonstrate ChainMap for combining multiple mappings."""
        print("\n=== ChainMap Demonstration ===")
        
        # Configuration hierarchy: command line > environment > defaults
        defaults = {'debug': False, 'verbose': False, 'timeout': 30}
        environment = {'debug': True, 'host': 'localhost'}
        command_line = {'verbose': True, 'port': 8080}
        
        config = ChainMap(command_line, environment, defaults)
        
        print("Configuration hierarchy (command_line > environment > defaults):")
        print(f"  debug: {config['debug']} (from {config.maps})")
        print(f"  verbose: {config['verbose']} (from command line)")
        print(f"  timeout: {config['timeout']} (from defaults)")
        print(f"  host: {config['host']} (from environment)")
        
        # Show all configurations
        print("\nAll configurations:")
        for i, mapping in enumerate(config.maps):
            source = ["command_line", "environment", "defaults"][i]
            print(f"  {source}: {mapping}")
    
    def demonstrate_itertools(self):
        """Demonstrate itertools for advanced iteration patterns."""
        print("\n=== Itertools Demonstration ===")
        
        # Combinations and permutations
        departments = ["Engineering", "Sales", "Design"]
        print(f"Original departments: {departments}")
        
        # All combinations of 2 departments
        combinations = list(itertools.combinations(departments, 2))
        print(f"Combinations (2): {combinations}")
        
        # All permutations of 2 departments
        permutations = list(itertools.permutations(departments, 2))
        print(f"Permutations (2): {permutations}")
        
        # Cartesian product
        sizes = ["S", "M", "L"]
        colors = ["Red", "Blue"]
        products = list(itertools.product(sizes, colors))
        print(f"Product variants: {products}")
        
        # Grouping data
        salary_groups = itertools.groupby(
            sorted(self.employees, key=lambda e: e.salary // 10000),
            key=lambda e: e.salary // 10000
        )
        
        print("\nEmployees grouped by salary range (10k intervals):")
        for salary_range, group in salary_groups:
            employees_in_range = list(group)
            print(f"  ${salary_range}0k-${salary_range+1}0k: {[e.name for e in employees_in_range]}")
        
        # Infinite iterators (with limits for demo)
        print("\nInfinite iterators (limited for demo):")
        
        # Count from 10 by steps of 5
        counter = itertools.count(10, 5)
        print(f"Count(10, 5): {[next(counter) for _ in range(5)]}")
        
        # Cycle through values
        colors_cycle = itertools.cycle(["red", "green", "blue"])
        print(f"Cycle colors: {[next(colors_cycle) for _ in range(8)]}")
        
        # Repeat value
        repeated = itertools.repeat("hello", 3)
        print(f"Repeat 'hello': {list(repeated)}")
    
    def demonstrate_functools(self):
        """Demonstrate functools for functional programming utilities."""
        print("\n=== Functools Demonstration ===")
        
        # Reduce for aggregations
        total_salary = functools.reduce(
            operator.add, 
            [emp.salary for emp in self.employees]
        )
        print(f"Total salary (using reduce): ${total_salary:,.2f}")
        
        # Partial function application
        def multiply(x, y, z):
            return x * y * z
        
        # Create a function that always multiplies by 2 and 3
        multiply_by_6 = functools.partial(multiply, 2, 3)
        print(f"multiply_by_6(4) = {multiply_by_6(4)}")
        
        # Cache expensive computations
        @functools.lru_cache(maxsize=128)
        def expensive_computation(n):
            """Simulate expensive computation with fibonacci."""
            if n < 2:
                return n
            return expensive_computation(n-1) + expensive_computation(n-2)
        
        # Time the cached function
        start_time = time.time()
        result = expensive_computation(30)
        first_time = time.time() - start_time
        
        start_time = time.time()
        result2 = expensive_computation(30)  # Should be cached
        second_time = time.time() - start_time
        
        print(f"Fibonacci(30) = {result}")
        print(f"First call time: {first_time:.6f}s")
        print(f"Second call time (cached): {second_time:.6f}s")
        print(f"Cache info: {expensive_computation.cache_info()}")
    
    def demonstrate_heapq(self):
        """Demonstrate heapq for priority queue operations."""
        print("\n=== Heapq Demonstration ===")
        
        # Priority queue for task scheduling
        tasks = []
        
        # Add tasks with priorities (lower number = higher priority)
        heapq.heappush(tasks, (1, "Critical bug fix"))
        heapq.heappush(tasks, (3, "Documentation update"))
        heapq.heappush(tasks, (2, "Feature implementation"))
        heapq.heappush(tasks, (1, "Security patch"))
        
        print("Processing tasks by priority:")
        while tasks:
            priority, task = heapq.heappop(tasks)
            print(f"  Priority {priority}: {task}")
        
        # Find top N largest/smallest items
        salaries = [emp.salary for emp in self.employees]
        print(f"\nAll salaries: {salaries}")
        print(f"Top 2 highest salaries: {heapq.nlargest(2, salaries)}")
        print(f"Top 2 lowest salaries: {heapq.nsmallest(2, salaries)}")
        
        # Complex objects with key function
        top_2_earners = heapq.nlargest(2, self.employees, key=lambda e: e.salary)
        print(f"Top 2 earners: {[(e.name, e.salary) for e in top_2_earners]}")

if __name__ == "__main__":
    demo = AdvancedCollectionsDemo()
    
    demo.demonstrate_counter()
    demo.demonstrate_defaultdict()
    demo.demonstrate_deque()
    demo.demonstrate_chainmap()
    demo.demonstrate_itertools()
    demo.demonstrate_functools()
    demo.demonstrate_heapq()
```

### Exercise 5: Package Distribution and Setup

**Objective**: Create installable packages with proper setup and distribution
**Time Estimate**: 45 minutes
**Difficulty**: Advanced

#### Part A: Creating a Distributable Package

```python
# File: distribution_examples/mymath_package/setup.py
"""
Setup script for MyMath package distribution.

This script configures the package for distribution via pip install.
"""

from setuptools import setup, find_packages
import pathlib

# Get the long description from the README file
HERE = pathlib.Path(__file__).parent
README = (HERE / "README.md").read_text()

setup(
    name="mymath-advanced",
    version="1.0.0",
    description="Advanced mathematical operations and utilities",
    long_description=README,
    long_description_content_type="text/markdown",
    url="https://github.com/username/mymath-advanced",
    author="Your Name",
    author_email="your.email@example.com",
    license="MIT",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    packages=find_packages(exclude=["tests", "*.tests", "*.tests.*", "tests.*"]),
    include_package_data=True,
    install_requires=[
        "numpy>=1.20.0",
        "scipy>=1.7.0",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov",
            "black",
            "flake8",
            "mypy",
        ],
        "plotting": [
            "matplotlib>=3.3.0",
            "seaborn>=0.11.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "mymath-calc=mymath.cli:main",
        ],
    },
    python_requires=">=3.8",
    project_urls={
        "Bug Reports": "https://github.com/username/mymath-advanced/issues",
        "Source": "https://github.com/username/mymath-advanced",
        "Documentation": "https://mymath-advanced.readthedocs.io/",
    },
)
```

```python
# File: distribution_examples/mymath_package/mymath/__init__.py
"""
MyMath - Advanced Mathematical Operations Package

A comprehensive package providing advanced mathematical operations,
statistical functions, and numerical computing utilities.

Modules:
    algebra: Algebraic operations and equation solving
    statistics: Statistical analysis and probability distributions
    geometry: Geometric calculations and spatial operations
    calculus: Differential and integral calculus operations

Version: 1.0.0
"""

__version__ = "1.0.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

# Import main classes and functions for easy access
from .algebra import EquationSolver, Matrix
from .statistics import StatisticalAnalyzer, ProbabilityDistribution
from .geometry import Point2D, Point3D, Shape
from .calculus import Derivative, Integral

# Package-level constants
PI = 3.141592653589793
E = 2.718281828459045
GOLDEN_RATIO = 1.618033988749895

# Package metadata
__all__ = [
    'EquationSolver', 'Matrix',
    'StatisticalAnalyzer', 'ProbabilityDistribution',
    'Point2D', 'Point3D', 'Shape',
    'Derivative', 'Integral',
    'PI', 'E', 'GOLDEN_RATIO'
]

def get_version():
    """Return package version."""
    return __version__

def get_package_info():
    """Return comprehensive package information."""
    return {
        'name': 'mymath-advanced',
        'version': __version__,
        'author': __author__,
        'email': __email__,
        'modules': ['algebra', 'statistics', 'geometry', 'calculus'],
        'constants': {'PI': PI, 'E': E, 'GOLDEN_RATIO': GOLDEN_RATIO}
    }
```

```markdown
# File: distribution_examples/mymath_package/README.md

# MyMath Advanced

A comprehensive Python package for advanced mathematical operations, statistical analysis, and numerical computing.

## Installation

### From PyPI (when published)
```bash
pip install mymath-advanced
```

### From Source
```bash
git clone https://github.com/username/mymath-advanced.git
cd mymath-advanced
pip install -e .
```

### Development Installation
```bash
git clone https://github.com/username/mymath-advanced.git
cd mymath-advanced
pip install -e ".[dev]"
```

## Quick Start

```python
import mymath

# Solve algebraic equations
solver = mymath.EquationSolver()
solutions = solver.solve_quadratic(1, -5, 6)
print(f"Solutions: {solutions}")

# Statistical analysis
analyzer = mymath.StatisticalAnalyzer([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(f"Mean: {analyzer.mean()}")
print(f"Standard deviation: {analyzer.std_dev()}")

# Geometric calculations
point1 = mymath.Point2D(0, 0)
point2 = mymath.Point2D(3, 4)
distance = point1.distance_to(point2)
print(f"Distance: {distance}")
```

## Features

- **Algebra Module**: Equation solving, matrix operations, polynomial manipulation
- **Statistics Module**: Descriptive statistics, probability distributions, hypothesis testing
- **Geometry Module**: 2D/3D point operations, shape calculations, transformations
- **Calculus Module**: Numerical differentiation and integration

## Documentation

Full documentation is available at [mymath-advanced.readthedocs.io](https://mymath-advanced.readthedocs.io/)

## Contributing

Contributions are welcome! Please read our [Contributing Guide](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
```

```python
# File: distribution_examples/mymath_package/mymath/cli.py
"""
Command-line interface for MyMath package.

Provides a simple calculator interface for testing package functionality.
"""

import argparse
import sys
from . import algebra, statistics, geometry

def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="MyMath Advanced Calculator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  mymath-calc quadratic 1 -5 6
  mymath-calc stats mean 1,2,3,4,5
  mymath-calc distance 0,0 3,4
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Quadratic equation solver
    quad_parser = subparsers.add_parser('quadratic', help='Solve quadratic equation')
    quad_parser.add_argument('a', type=float, help='Coefficient a')
    quad_parser.add_argument('b', type=float, help='Coefficient b')
    quad_parser.add_argument('c', type=float, help='Coefficient c')
    
    # Statistics calculator
    stats_parser = subparsers.add_parser('stats', help='Calculate statistics')
    stats_parser.add_argument('operation', choices=['mean', 'median', 'std'], 
                             help='Statistical operation')
    stats_parser.add_argument('data', help='Comma-separated numbers')
    
    # Distance calculator
    dist_parser = subparsers.add_parser('distance', help='Calculate distance between points')
    dist_parser.add_argument('point1', help='Point 1 as x,y')
    dist_parser.add_argument('point2', help='Point 2 as x,y')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    try:
        if args.command == 'quadratic':
            solver = algebra.EquationSolver()
            solutions = solver.solve_quadratic(args.a, args.b, args.c)
            print(f"Solutions: {solutions}")
        
        elif args.command == 'stats':
            data = [float(x.strip()) for x in args.data.split(',')]
            analyzer = statistics.StatisticalAnalyzer(data)
            
            if args.operation == 'mean':
                result = analyzer.mean()
            elif args.operation == 'median':
                result = analyzer.median()
            elif args.operation == 'std':
                result = analyzer.std_dev()
            
            print(f"{args.operation.title()}: {result}")
        
        elif args.command == 'distance':
            x1, y1 = map(float, args.point1.split(','))
            x2, y2 = map(float, args.point2.split(','))
            
            point1 = geometry.Point2D(x1, y1)
            point2 = geometry.Point2D(x2, y2)
            
            distance = point1.distance_to(point2)
            print(f"Distance: {distance}")
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

---

## 💻 Code Examples

### Example 1: Complete Module Development Workflow

```python
# File: enterprise_project/workflow_demo.py
"""
Complete demonstration of enterprise module development workflow
including design, implementation, testing, and documentation.
"""

import sys
import os
from pathlib import Path
import importlib.util
import subprocess

class ModuleDevelopmentWorkflow:
    """
    Demonstrates professional module development practices.
    """
    
    def __init__(self, project_name: str):
        """
        Initialize development workflow.
        
        Args:
            project_name: Name of the project to develop
        """
        self.project_name = project_name
        self.project_path = Path.cwd() / project_name
        self.src_path = self.project_path / "src"
        self.tests_path = self.project_path / "tests"
        self.docs_path = self.project_path / "docs"
    
    def create_project_structure(self):
        """Create standard Python project structure."""
        print(f"Creating project structure for {self.project_name}")
        
        # Create directories
        directories = [
            self.project_path,
            self.src_path / self.project_name,
            self.tests_path,
            self.docs_path,
            self.project_path / "scripts",
            self.project_path / "examples",
        ]
        
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
            print(f"  Created: {directory}")
        
        # Create essential files
        files = {
            self.project_path / "README.md": self._generate_readme(),
            self.project_path / "setup.py": self._generate_setup(),
            self.project_path / "requirements.txt": self._generate_requirements(),
            self.project_path / ".gitignore": self._generate_gitignore(),
            self.src_path / self.project_name / "__init__.py": self._generate_init(),
            self.tests_path / "__init__.py": "",
            self.tests_path / f"test_{self.project_name}.py": self._generate_test(),
        }
        
        for file_path, content in files.items():
            file_path.write_text(content, encoding='utf-8')
            print(f"  Created: {file_path}")
    
    def _generate_readme(self) -> str:
        """Generate README.md content."""
        return f"""# {self.project_name.title()}

A Python package for [brief description].

## Installation

```bash
pip install {self.project_name}
```

## Usage

```python
import {self.project_name}

# Example usage
```

## Development

```bash
# Clone repository
git clone https://github.com/username/{self.project_name}.git
cd {self.project_name}

# Install in development mode
pip install -e .

# Run tests
python -m pytest tests/

# Build documentation
cd docs
make html
```

## License

MIT License
"""
    
    def _generate_setup(self) -> str:
        """Generate setup.py content."""
        return f'''"""Setup script for {self.project_name} package."""

from setuptools import setup, find_packages

setup(
    name="{self.project_name}",
    version="0.1.0",
    description="A Python package for [brief description]",
    author="Your Name",
    author_email="your.email@example.com",
    packages=find_packages(where="src"),
    package_dir={{"": "src"}},
    python_requires=">=3.8",
    install_requires=[
        # Add dependencies here
    ],
    extras_require={{
        "dev": [
            "pytest",
            "pytest-cov",
            "black",
            "flake8",
        ],
    }},
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)
'''
    
    def _generate_requirements(self) -> str:
        """Generate requirements.txt content."""
        return """# Production dependencies
# Add your dependencies here

# Development dependencies (install with: pip install -r requirements-dev.txt)
"""
    
    def _generate_gitignore(self) -> str:
        """Generate .gitignore content."""
        return """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
.env
.venv
env/
venv/
ENV/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Testing
.coverage
.pytest_cache/
htmlcov/

# Documentation
docs/_build/
"""
    
    def _generate_init(self) -> str:
        """Generate __init__.py content."""
        return f'''"""
{self.project_name.title()} - A Python Package

[Package description]
"""

__version__ = "0.1.0"
__author__ = "Your Name"

# Import main classes/functions here
# from .main_module import MainClass

__all__ = [
    # List public API here
]
'''
    
    def _generate_test(self) -> str:
        """Generate test file content."""
        return f'''"""Tests for {self.project_name} package."""

import unittest
import sys
import os

# Add src to path for importing
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import {self.project_name}

class Test{self.project_name.title()}(unittest.TestCase):
    """Test cases for {self.project_name} package."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        pass
    
    def tearDown(self):
        """Clean up after each test method."""
        pass
    
    def test_version(self):
        """Test that version is defined."""
        self.assertTrue(hasattr({self.project_name}, '__version__'))
        self.assertIsInstance({self.project_name}.__version__, str)
    
    def test_basic_functionality(self):
        """Test basic package functionality."""
        # Add your tests here
        self.assertTrue(True)

if __name__ == '__main__':
    unittest.main()
'''
    
    def demonstrate_import_mechanisms(self):
        """Demonstrate various import mechanisms with the created project."""
        print(f"\n=== Import Mechanisms Demo ===")
        
        # Add project to sys.path temporarily
        project_src = str(self.src_path)
        if project_src not in sys.path:
            sys.path.insert(0, project_src)
        
        try:
            # Dynamic import
            spec = importlib.util.spec_from_file_location(
                self.project_name,
                self.src_path / self.project_name / "__init__.py"
            )
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            
            print(f"Successfully imported {self.project_name}")
            print(f"Version: {getattr(module, '__version__', 'Not defined')}")
            print(f"Author: {getattr(module, '__author__', 'Not defined')}")
            
        except Exception as e:
            print(f"Import failed: {e}")
        
        finally:
            # Clean up sys.path
            if project_src in sys.path:
                sys.path.remove(project_src)
    
    def run_development_commands(self):
        """Demonstrate common development commands."""
        print(f"\n=== Development Commands Demo ===")
        
        commands = [
            ("Check Python version", [sys.executable, "--version"]),
            ("List installed packages", [sys.executable, "-m", "pip", "list"]),
            ("Validate setup.py", [sys.executable, "setup.py", "check"]),
        ]
        
        original_cwd = os.getcwd()
        
        try:
            os.chdir(self.project_path)
            
            for description, command in commands:
                print(f"\n{description}:")
                try:
                    result = subprocess.run(
                        command,
                        capture_output=True,
                        text=True,
                        timeout=10
                    )
                    if result.returncode == 0:
                        print(f"  Success: {result.stdout.strip()[:100]}...")
                    else:
                        print(f"  Error: {result.stderr.strip()[:100]}...")
                except subprocess.TimeoutExpired:
                    print("  Timeout: Command took too long")
                except Exception as e:
                    print(f"  Exception: {e}")
        
        finally:
            os.chdir(original_cwd)

def main():
    """Main function demonstrating the complete workflow."""
    print("=== Enterprise Module Development Workflow ===")
    
    # Create a sample project
    workflow = ModuleDevelopmentWorkflow("sample_project")
    
    # Create project structure
    workflow.create_project_structure()
    
    # Demonstrate import mechanisms
    workflow.demonstrate_import_mechanisms()
    
    # Show development commands
    workflow.run_development_commands()
    
    print("\n=== Workflow Complete ===")
    print("Next steps:")
    print("1. Navigate to the project directory")
    print("2. Set up virtual environment")
    print("3. Install in development mode: pip install -e .")
    print("4. Start developing your modules")
    print("5. Write tests and documentation")
    print("6. Use version control (git)")

if __name__ == "__main__":
    main()
```
            
        # Show module search path index
        if hasattr(module, '__file__') and module.__file__:
            module_dir = os.path.dirname(module.__file__)
            for i, path in enumerate(sys.path):
                if os.path.exists(path) and os.path.commonpath([path, module_dir]) == path:
                    print(f"Found in sys.path[{i}]: {path}")
                    break
                    
    except ImportError as e:
        print(f"Module not found: {e}")
    print()

if __name__ == "__main__":
    display_module_search_path()
    demonstrate_path_manipulation()
    
    # Test with common modules
    test_modules = ['os', 'sys', 'math', 'json', 'datetime']
    for module in test_modules:
        find_module_location(module)
```

### Exercise 2: Creating Comprehensive Custom Modules

**Objective**: Build well-structured, documented custom modules with proper error handling
**Time Estimate**: 60 minutes
**Difficulty**: Intermediate

#### Part A: Utility Module with Multiple Classes

```python
# File: custom_modules/data_processor.py
"""
Data Processing Utility Module

This module provides classes and functions for common data processing tasks
including validation, transformation, and analysis.

Classes:
    DataValidator: Validates various data types and formats
    DataTransformer: Transforms data between different formats
    DataAnalyzer: Performs statistical analysis on datasets

Functions:
    clean_text: Clean and normalize text data
    parse_date: Parse dates from various string formats
    calculate_statistics: Calculate basic statistics for numeric data

Example:
    >>> from data_processor import DataValidator, clean_text
    >>> validator = DataValidator()
    >>> validator.is_email("user@example.com")
    True
    >>> clean_text("  Hello World!  ")
    'hello world'
"""

import re
import json
import csv
import datetime
from typing import Any, Dict, List, Optional, Union, Tuple
from pathlib import Path
import statistics
from dataclasses import dataclass
from enum import Enum

# Module constants
DEFAULT_DATE_FORMATS = [
    "%Y-%m-%d",
    "%d/%m/%Y",
    "%m/%d/%Y",
    "%d-%m-%Y",
    "%Y/%m/%d"
]

EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
PHONE_REGEX = re.compile(r'^\+?1?[-.\s]?\(?([0-9]{3})\)?[-.\s]?([0-9]{3})[-.\s]?([0-9]{4})$')

class DataType(Enum):
    """Enumeration of supported data types for validation."""
    STRING = "string"
    INTEGER = "integer"
    FLOAT = "float"
    BOOLEAN = "boolean"
    EMAIL = "email"
    PHONE = "phone"
    DATE = "date"
    URL = "url"

@dataclass
class ValidationResult:
    """Result of data validation operation."""
    is_valid: bool
    data_type: DataType
    value: Any
    error_message: Optional[str] = None
    suggestions: Optional[List[str]] = None

class DataValidator:
    """
    Comprehensive data validator for various data types and formats.
    
    This class provides methods to validate common data types including
    emails, phone numbers, dates, and custom validation rules.
    """
    
    def __init__(self, strict_mode: bool = False):
        """
        Initialize the data validator.
        
        Args:
            strict_mode: If True, applies stricter validation rules
        """
        self.strict_mode = strict_mode
        self.validation_history = []
    
    def is_email(self, email: str) -> bool:
        """
        Validate email address format.
        
        Args:
            email: Email address to validate
            
        Returns:
            True if email format is valid, False otherwise
        """
        if not isinstance(email, str):
            return False
        return bool(EMAIL_REGEX.match(email.strip()))
    
    def is_phone(self, phone: str) -> bool:
        """
        Validate phone number format (US format).
        
        Args:
            phone: Phone number to validate
            
        Returns:
            True if phone format is valid, False otherwise
        """
        if not isinstance(phone, str):
            return False
        return bool(PHONE_REGEX.match(phone.strip()))
    
    def is_date(self, date_str: str, formats: Optional[List[str]] = None) -> bool:
        """
        Validate if string can be parsed as a date.
        
        Args:
            date_str: Date string to validate
            formats: List of date formats to try (uses defaults if None)
            
        Returns:
            True if date can be parsed, False otherwise
        """
        if not isinstance(date_str, str):
            return False
        
        formats = formats or DEFAULT_DATE_FORMATS
        
        for fmt in formats:
            try:
                datetime.datetime.strptime(date_str.strip(), fmt)
                return True
            except ValueError:
                continue
        return False
    
    def validate_range(self, value: Union[int, float], min_val: Optional[Union[int, float]] = None,
                      max_val: Optional[Union[int, float]] = None) -> bool:
        """
        Validate if numeric value is within specified range.
        
        Args:
            value: Numeric value to validate
            min_val: Minimum allowed value (inclusive)
            max_val: Maximum allowed value (inclusive)
            
        Returns:
            True if value is within range, False otherwise
        """
        if not isinstance(value, (int, float)):
            return False
        
        if min_val is not None and value < min_val:
            return False
        
        if max_val is not None and value > max_val:
            return False
        
        return True
    
    def validate_length(self, text: str, min_length: Optional[int] = None,
                       max_length: Optional[int] = None) -> bool:
        """
        Validate string length constraints.
        
        Args:
            text: String to validate
            min_length: Minimum required length
            max_length: Maximum allowed length
            
        Returns:
            True if length constraints are met, False otherwise
        """
        if not isinstance(text, str):
            return False
        
        length = len(text)
        
        if min_length is not None and length < min_length:
            return False
        
        if max_length is not None and length > max_length:
            return False
        
        return True
    
    def comprehensive_validate(self, value: Any, data_type: DataType,
                             **constraints) -> ValidationResult:
        """
        Perform comprehensive validation with detailed results.
        
        Args:
            value: Value to validate
            data_type: Expected data type
            **constraints: Additional validation constraints
            
        Returns:
            ValidationResult object with detailed validation information
        """
        try:
            if data_type == DataType.EMAIL:
                is_valid = self.is_email(value)
            elif data_type == DataType.PHONE:
                is_valid = self.is_phone(value)
            elif data_type == DataType.DATE:
                is_valid = self.is_date(value)
            elif data_type == DataType.INTEGER:
                is_valid = isinstance(value, int)
                if is_valid and constraints:
                    is_valid = self.validate_range(value, 
                                                 constraints.get('min_val'),
                                                 constraints.get('max_val'))
            elif data_type == DataType.FLOAT:
                is_valid = isinstance(value, (int, float))
                if is_valid and constraints:
                    is_valid = self.validate_range(float(value),
                                                 constraints.get('min_val'),
                                                 constraints.get('max_val'))
            elif data_type == DataType.STRING:
                is_valid = isinstance(value, str)
                if is_valid and constraints:
                    is_valid = self.validate_length(value,
                                                  constraints.get('min_length'),
                                                  constraints.get('max_length'))
            else:
                is_valid = False
            
            result = ValidationResult(
                is_valid=is_valid,
                data_type=data_type,
                value=value,
                error_message=None if is_valid else f"Invalid {data_type.value}",
                suggestions=self._get_suggestions(value, data_type) if not is_valid else None
            )
            
            self.validation_history.append(result)
            return result
            
        except Exception as e:
            return ValidationResult(
                is_valid=False,
                data_type=data_type,
                value=value,
                error_message=f"Validation error: {str(e)}"
            )
    
    def _get_suggestions(self, value: Any, data_type: DataType) -> List[str]:
        """Generate suggestions for invalid data."""
        suggestions = []
        
        if data_type == DataType.EMAIL and isinstance(value, str):
            if '@' not in value:
                suggestions.append("Email must contain @ symbol")
            if '.' not in value.split('@')[-1] if '@' in value else False:
                suggestions.append("Email domain must contain a dot")
        
        elif data_type == DataType.PHONE and isinstance(value, str):
            suggestions.append("Use format: (123) 456-7890 or 123-456-7890")
        
        elif data_type == DataType.DATE and isinstance(value, str):
            suggestions.extend([f"Try format: {fmt}" for fmt in DEFAULT_DATE_FORMATS[:3]])
        
        return suggestions
    
    def get_validation_summary(self) -> Dict[str, Any]:
        """Get summary of validation history."""
        total = len(self.validation_history)
        valid = sum(1 for r in self.validation_history if r.is_valid)
        
        return {
            'total_validations': total,
            'valid_count': valid,
            'invalid_count': total - valid,
            'success_rate': (valid / total * 100) if total > 0 else 0,
            'data_types_tested': list(set(r.data_type.value for r in self.validation_history))
        }

class DataTransformer:
    """
    Data transformation utilities for converting between different formats.
    """
    
    @staticmethod
    def dict_to_json(data: Dict[str, Any], indent: int = 2) -> str:
        """Convert dictionary to JSON string."""
        try:
            return json.dumps(data, indent=indent, default=str)
        except TypeError as e:
            raise ValueError(f"Cannot serialize data to JSON: {e}")
    
    @staticmethod
    def json_to_dict(json_str: str) -> Dict[str, Any]:
        """Convert JSON string to dictionary."""
        try:
            return json.loads(json_str)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON format: {e}")
    
    @staticmethod
    def list_to_csv(data: List[Dict[str, Any]], filename: str) -> None:
        """Convert list of dictionaries to CSV file."""
        if not data:
            raise ValueError("No data to write")
        
        fieldnames = data[0].keys()
        
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
    
    @staticmethod
    def csv_to_list(filename: str) -> List[Dict[str, Any]]:
        """Convert CSV file to list of dictionaries."""
        data = []
        
        with open(filename, 'r', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                data.append(dict(row))
        
        return data
    
    @staticmethod
    def normalize_text(text: str, lowercase: bool = True, 
                      remove_special: bool = False) -> str:
        """
        Normalize text by applying various transformations.
        
        Args:
            text: Text to normalize
            lowercase: Convert to lowercase
            remove_special: Remove special characters
            
        Returns:
            Normalized text
        """
        if not isinstance(text, str):
            raise TypeError("Input must be a string")
        
        result = text.strip()
        
        if lowercase:
            result = result.lower()
        
        if remove_special:
            result = re.sub(r'[^a-zA-Z0-9\s]', '', result)
        
        # Normalize whitespace
        result = re.sub(r'\s+', ' ', result)
        
        return result

# Module-level utility functions
def clean_text(text: str) -> str:
    """
    Clean and normalize text data.
    
    Args:
        text: Text to clean
        
    Returns:
        Cleaned text in lowercase with normalized whitespace
    """
    transformer = DataTransformer()
    return transformer.normalize_text(text, lowercase=True, remove_special=False)

def parse_date(date_str: str, formats: Optional[List[str]] = None) -> Optional[datetime.datetime]:
    """
    Parse date string using multiple format attempts.
    
    Args:
        date_str: Date string to parse
        formats: List of date formats to try
        
    Returns:
        Parsed datetime object or None if parsing fails
    """
    formats = formats or DEFAULT_DATE_FORMATS
    
    for fmt in formats:
        try:
            return datetime.datetime.strptime(date_str.strip(), fmt)
        except ValueError:
            continue
    
    return None

def calculate_statistics(numbers: List[Union[int, float]]) -> Dict[str, float]:
    """
    Calculate basic statistics for a list of numbers.
    
    Args:
        numbers: List of numeric values
        
    Returns:
        Dictionary containing statistical measures
        
    Raises:
        ValueError: If list is empty or contains non-numeric values
    """
    if not numbers:
        raise ValueError("Cannot calculate statistics for empty list")
    
    if not all(isinstance(x, (int, float)) for x in numbers):
        raise ValueError("All values must be numeric")
    
    return {
        'count': len(numbers),
        'sum': sum(numbers),
        'mean': statistics.mean(numbers),
        'median': statistics.median(numbers),
        'mode': statistics.mode(numbers) if len(set(numbers)) < len(numbers) else None,
        'std_dev': statistics.stdev(numbers) if len(numbers) > 1 else 0,
        'variance': statistics.variance(numbers) if len(numbers) > 1 else 0,
        'min': min(numbers),
        'max': max(numbers),
        'range': max(numbers) - min(numbers)
    }

# Module initialization and metadata
__version__ = "1.0.0"
__author__ = "Python Lab Student"
__email__ = "student@example.com"

if __name__ == "__main__":
    # Module self-test when run directly
    print("Data Processor Module - Self Test")
    print("=" * 40)
    
    # Test validator
    validator = DataValidator()
    print(f"Email validation: {validator.is_email('test@example.com')}")
    print(f"Phone validation: {validator.is_phone('(555) 123-4567')}")
    
    # Test transformer
    sample_text = "  Hello, World!  "
    cleaned = clean_text(sample_text)
    print(f"Text cleaning: '{sample_text}' -> '{cleaned}'")
    
    # Test statistics
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    stats = calculate_statistics(numbers)
    print(f"Statistics for {numbers}:")
    print(f"  Mean: {stats['mean']:.2f}")
    print(f"  Std Dev: {stats['std_dev']:.2f}")
```

---

## 💻 Code Examples

---

## ✅ Verification Tests

Run the following tests to verify your implementation:

### Test 1: Verify Modules & Packages: Importing, creating custom modules, standard library modules Implementation

**Type**: unit_test | **Points**: 10

```python
import unittest

class TestModules&PackagesImporting,creatingcustommodules,standardlibrarymodules(unittest.TestCase):
    
    def test_basic_functionality(self):
        """Test basic functionality of Modules & Packages: Importing, creating custom modules, standard library modules"""
        # Add your test implementation here
        self.assertTrue(True, "Basic functionality test")
    
    def test_edge_cases(self):
        """Test edge cases for Modules & Packages: Importing, creating custom modules, standard library modules"""
        # Add edge case tests here
        self.assertTrue(True, "Edge cases test")
    
    def test_error_handling(self):
        """Test error handling for Modules & Packages: Importing, creating custom modules, standard library modules"""
        # Add error handling tests here
        self.assertTrue(True, "Error handling test")

if __name__ == "__main__":
---

## 🏆 Lab Completion

✅ **Checklist for Lab Completion**:

- [ ] **Environment Setup**: Virtual environment created and dependencies installed
- [ ] **Exercise 1 Completed**: Basic import mechanisms and module path manipulation implemented
- [ ] **Exercise 2 Completed**: Comprehensive custom modules with proper documentation created
- [ ] **Exercise 3 Completed**: Package hierarchies with proper initialization developed
- [ ] **Exercise 4 Completed**: Standard library features effectively utilized
- [ ] **Exercise 5 Completed**: Distributable package with setup.py created
- [ ] **Verification Tests**: All test suites pass with comprehensive coverage
- [ ] **Advanced Challenge**: Enterprise ERP system architecture implemented (optional)
- [ ] **Code Quality**: All code properly documented with type hints and docstrings
- [ ] **Performance**: Import optimization and lazy loading patterns applied
- [ ] **Best Practices**: Professional development patterns and architecture principles followed

**Congratulations!** 🎉 You have successfully mastered Python modules and packages! You've learned:

- ✅ Advanced import mechanisms and module discovery
- ✅ Custom module creation with professional structure
- ✅ Package architecture and distribution setup  
- ✅ Standard library mastery for common tasks
- ✅ Enterprise-level module design patterns
- ✅ Performance optimization techniques
- ✅ Comprehensive testing strategies

Your skills now include professional module development, package distribution, and enterprise architecture patterns that are essential for large-scale Python applications.

---

## 📈 Next Steps

1. **Advanced Topics**: Explore async modules, C extensions, and performance profiling
2. **Real-World Projects**: Apply learned patterns to actual business applications
3. **Open Source**: Contribute to open-source packages using best practices
4. **Architecture**: Study microservices and distributed system module patterns
5. **DevOps**: Learn about package deployment, CI/CD, and production monitoring

---

## 📞 Support

If you encounter any issues:
1. Check the troubleshooting guide and error messages
2. Review the professional tips and best practices
3. Test individual components before integration
4. Consult Python documentation for standard library features
5. Seek help from the development community

---

## 📚 Additional Resources

- **Official Documentation**: [Python Module Documentation](https://docs.python.org/3/tutorial/modules.html)
- **Package Distribution**: [Python Packaging User Guide](https://packaging.python.org/)
- **Best Practices**: [The Hitchhiker's Guide to Python](https://docs.python-guide.org/)
- **Advanced Patterns**: [Architecture Patterns with Python](https://www.cosmicpython.com/)
- **Performance**: [Python Performance Tips](https://wiki.python.org/moin/PythonSpeed/PerformanceTips)

---

*Happy coding and building amazing modular Python applications! 🚀📦*
