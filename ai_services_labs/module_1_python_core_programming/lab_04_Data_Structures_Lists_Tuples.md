# Lab 04: Data Structures - Lists, Tuples, Dictionaries, Sets

## 📋 Lab Information

- **Module**: Module 1 - Python Core Programming
- **Lab Number**: 04
- **Difficulty Level**: Beginner to Intermediate
- **Estimated Time**: 2-3 hours
- **Prerequisites**: Labs 01-03 (Development Environment, Basic Syntax, Control Flow)
- **Created**: 2025-01-06

---

## 🎯 Learning Objectives

By the end of this lab, you will be able to:

1. **Master Python's core data structures**: Lists, Tuples, Dictionaries, and Sets
2. **Choose appropriate data structures** for different scenarios and use cases
3. **Perform advanced operations** including indexing, slicing, and comprehensions
4. **Implement real-world applications** using combined data structures
5. **Apply best practices** for memory efficiency and performance optimization
6. **Debug and troubleshoot** data structure-related issues effectively

---

## 📚 Prerequisites

**Required Knowledge:**
- Python basic syntax and variables (Lab 02)
- Control flow structures (Lab 03)
- Basic understanding of programming concepts

**Required Software:**
- Python 3.8+ with development environment (Lab 01)
- VS Code or preferred IDE
- Git for version control

**Verify Prerequisites:**
```python
# Run this to ensure you're ready
import sys
print(f"Python version: {sys.version}")
print("✅ Ready to explore data structures!")
```

---

## 🔧 Environment Setup

### Quick Setup Verification

```python
# Test your environment
def verify_environment():
    """Verify Python environment is ready for data structures lab."""
    
    import sys
    import time
    from collections import defaultdict, Counter
    
    print("🔧 Environment Verification")
    print("=" * 30)
    
    print(f"Python Version: {sys.version}")
    print(f"Platform: {sys.platform}")
    
    # Test basic operations
    test_list = [1, 2, 3]
    test_dict = {"key": "value"}
    test_set = {1, 2, 3}
    test_tuple = (1, 2, 3)
    
    print(f"✅ List operations: {len(test_list)} items")
    print(f"✅ Dict operations: {len(test_dict)} items")
    print(f"✅ Set operations: {len(test_set)} items")
    print(f"✅ Tuple operations: {len(test_tuple)} items")
    
    # Test advanced collections
    try:
        dd = defaultdict(int)
        counter = Counter([1, 1, 2, 3])
        print("✅ Advanced collections available")
    except ImportError:
        print("⚠️  Some advanced collections not available")
    
    print("\n🎉 Environment ready for data structures!")

# Run verification
verify_environment()
```

### Development Environment Setup

```python
# Create our workspace for data structures
import os
import json
from pathlib import Path

def setup_lab_workspace():
    """Set up the lab workspace."""
    
    workspace_dir = Path("lab_04_data_structures")
    workspace_dir.mkdir(exist_ok=True)
    
    # Create subdirectories for different exercises
    subdirs = [
        "lists_exercises",
        "tuples_exercises", 
        "dictionaries_exercises",
        "sets_exercises",
        "advanced_exercises",
        "projects"
    ]
    
    for subdir in subdirs:
        (workspace_dir / subdir).mkdir(exist_ok=True)
    
    # Create a lab config file
    config = {
        "lab_name": "Data Structures",
        "lab_number": 4,
        "created": "2025-01-06",
        "topics": ["lists", "tuples", "dictionaries", "sets"],
        "difficulty": "beginner_to_intermediate"
    }
    
    with open(workspace_dir / "lab_config.json", "w") as f:
        json.dump(config, f, indent=2)
    
    print(f"✅ Lab workspace created at: {workspace_dir.absolute()}")
    return workspace_dir

# Set up workspace
workspace = setup_lab_workspace()
print("📁 Workspace ready for data structures exploration!")
```

---

## 📖 Core Concepts Overview

### Data Structure Comparison

| Structure | Ordered | Mutable | Duplicates | Key Features |
|-----------|---------|---------|------------|--------------|
| **List** | ✅ | ✅ | ✅ | Dynamic arrays, indexable |
| **Tuple** | ✅ | ❌ | ✅ | Immutable sequences |
| **Dictionary** | ✅* | ✅ | ❌ (keys) | Key-value pairs |
| **Set** | ❌ | ✅ | ❌ | Unique elements, fast lookup |

*Insertion order maintained (Python 3.7+)

### When to Use Each Structure

```python
def data_structure_guide():
    """Guide for choosing the right data structure."""
    
    scenarios = {
        "Use Lists when": [
            "You need ordered, changeable sequences",
            "You want to access items by index",
            "You need to append/remove items frequently",
            "You're working with homogeneous data collections"
        ],
        
        "Use Tuples when": [
            "You need immutable sequences",
            "You're returning multiple values from functions",
            "You need hashable sequences (dict keys)",
            "You want to ensure data integrity"
        ],
        
        "Use Dictionaries when": [
            "You need key-value mappings",
            "You want fast lookup by unique identifiers",
            "You're modeling real-world objects",
            "You need structured, labeled data"
        ],
        
        "Use Sets when": [
            "You need unique elements only",
            "You want fast membership testing",
            "You need mathematical set operations",
            "You're removing duplicates from sequences"
        ]
    }
    
    for category, uses in scenarios.items():
        print(f"\n🎯 {category}:")
        for use in uses:
            print(f"   • {use}")
    
    print("\n💡 Remember: Choose based on your specific needs!")

# Show the guide
data_structure_guide()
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

### Exercise 1: Hands-on: Data Structures: Lists, Tuples, Dictionaries, Sets

**Description**: Practical implementation of data structures: lists, tuples, dictionaries, sets

**Time Estimate**: 15-30 minutes

**Steps**:
1. Research and understand Data Structures: Lists, Tuples, Dictionaries, Sets
2. Set up necessary tools and libraries for Data Structures: Lists, Tuples, Dictionaries, Sets
3. Implement basic functionality related to Data Structures: Lists, Tuples, Dictionaries, Sets
4. Test and validate the implementation
5. Document findings and create examples

**Expected Outcome**: Working implementation demonstrating data structures: lists, tuples, dictionaries, sets

---

## 💻 Code Examples

---

## ✅ Verification Tests

Run the following tests to verify your implementation:

### Test 1: Verify Data Structures: Lists, Tuples, Dictionaries, Sets Implementation

**Type**: unit_test | **Points**: 10

```python
import unittest

class TestDataStructuresLists,Tuples,Dictionaries,Sets(unittest.TestCase):
    
    def test_basic_functionality(self):
        """Test basic functionality of Data Structures: Lists, Tuples, Dictionaries, Sets"""
        # Add your test implementation here
        self.assertTrue(True, "Basic functionality test")
    
    def test_edge_cases(self):
        """Test edge cases for Data Structures: Lists, Tuples, Dictionaries, Sets"""
        # Add edge case tests here
        self.assertTrue(True, "Edge cases test")
    
    def test_error_handling(self):
        """Test error handling for Data Structures: Lists, Tuples, Dictionaries, Sets"""
        # Add error handling tests here
        self.assertTrue(True, "Error handling test")

if __name__ == "__main__":
    unittest.main()
            
```

**Expected Result**: All tests pass

---

## 🔧 Troubleshooting Guide

### Import Error - Module not found

**Solution**: Ensure virtual environment is activated and required packages are installed using pip install

**Debug Command**: `pip list | grep <module_name>`

### Permission denied when running scripts

**Solution**: Check file permissions and ensure you have execute rights

**Debug Command**: `chmod +x script_name.py`

### API connection timeout

**Solution**: Check internet connection and API endpoint status. Verify API keys are correct

**Debug Command**: `curl -I <api_endpoint>`

### Out of memory error

**Solution**: Reduce batch size or data processing chunks. Close unnecessary applications

**Debug Command**: `htop or Task Manager to check memory usage`

---

## 📖 Additional Resources

- **Documentation**: [Official Python Documentation](https://docs.python.org/3/) - Comprehensive Python language reference
- **Tutorial**: [Real Python Tutorials](https://realpython.com/) - In-depth Python tutorials and guides

---

## 📝 Assessment Questions

### Question 1 (5 points)

**Type**: multiple_choice

**Question**: Which of the following best describes Data Structures: Lists, Tuples, Dictionaries, Sets?

- A fundamental concept in Data Structures: Lists, Tuples, Dictionaries, Sets
- An advanced technique in Data Structures: Lists, Tuples, Dictionaries, Sets
- A tool used for Data Structures: Lists, Tuples, Dictionaries, Sets
- A framework for Data Structures: Lists, Tuples, Dictionaries, Sets

**Correct Answer**: A
**Explanation**: Explanation about Data Structures: Lists, Tuples, Dictionaries, Sets fundamentals

### Question 2 (15 points)

**Type**: practical

**Question**: Implement a simple example demonstrating Data Structures: Lists, Tuples, Dictionaries, Sets

**Requirements**:
- Use appropriate syntax for Data Structures: Lists, Tuples, Dictionaries, Sets
- Include proper error handling
- Add comments explaining the code
- Test with sample data

---

## 🏆 Lab Completion

✅ **Checklist for Lab Completion**:

- [ ] Environment setup completed successfully
- [ ] All exercises completed with working code
- [ ] Verification tests pass
- [ ] Assessment questions answered
- [ ] Code is properly documented
- [ ] Solution is tested with edge cases

**Congratulations!** 🎉 You have successfully completed this lab. Make sure to save your work and push to version control if applicable.

---

## 📞 Support

If you encounter any issues:
1. Check the troubleshooting guide above
2. Review the additional resources
3. Consult with your instructor or peers
4. Post questions in the course forum

---

---

## 📝 Section 1: Lists - Dynamic Arrays

### Understanding Lists

Lists are Python's most versatile data structure - ordered, mutable sequences that can hold any type of data.

```python
# List fundamentals
def list_fundamentals():
    """Explore the basics of Python lists."""
    
    print("📝 List Fundamentals")
    print("=" * 25)
    
    # Creating lists
    empty_list = []
    numbers = [1, 2, 3, 4, 5]
    mixed_types = [1, "hello", 3.14, True, [1, 2, 3]]
    
    print("List Creation:")
    print(f"  Empty list: {empty_list}")
    print(f"  Numbers: {numbers}")
    print(f"  Mixed types: {mixed_types}")
    
    # List properties
    print(f"
List Properties:")
    print(f"  Length: {len(numbers)}")
    print(f"  Type: {type(numbers)}")
    print(f"  Memory size: {numbers.__sizeof__()} bytes")
    
    # Accessing elements
    print(f"
Accessing Elements:")
    print(f"  First element: {numbers[0]}")
    print(f"  Last element: {numbers[-1]}")
    print(f"  Middle element: {numbers[len(numbers)//2]}")
    
    return numbers

# Run fundamentals
my_list = list_fundamentals()
```

### Exercise 1: List Creation and Basic Operations

```python
def exercise_1_list_basics():
    """Exercise 1: Master list creation and basic operations."""
    
    print("
🏋️ Exercise 1: List Basics")
    print("=" * 30)
    
    # Task 1: Create different types of lists
    print("Task 1: Create specialized lists")
    
    # Your task: Create these lists
    fruits = ["apple", "banana", "cherry", "date", "elderberry"]
    temperatures = [20.5, 22.1, 19.8, 25.3, 18.7, 21.2]
    mixed_data = [42, "answer", 3.14159, True, None]
    nested_lists = [[1, 2], [3, 4], [5, 6]]
    
    print(f"✅ Fruits: {fruits}")
    print(f"✅ Temperatures: {temperatures}")
    print(f"✅ Mixed data: {mixed_data}")
    print(f"✅ Nested lists: {nested_lists}")
    
    # Task 2: List information and statistics
    print("
Task 2: Analyze your lists")
    
    def analyze_list(lst, name):
        """Analyze a list and print statistics."""
        print(f"
📊 Analysis of {name}:")
        print(f"   Length: {len(lst)}")
        print(f"   Type: {type(lst)}")
        print(f"   Contains numbers: {any(isinstance(x, (int, float)) for x in lst)}")
        print(f"   Contains strings: {any(isinstance(x, str) for x in lst)}")
        
        if all(isinstance(x, (int, float)) for x in lst if x is not None):
            print(f"   Sum: {sum(x for x in lst if isinstance(x, (int, float)))}")
            print(f"   Average: {sum(x for x in lst if isinstance(x, (int, float))) / len([x for x in lst if isinstance(x, (int, float))]): .2f}")
    
    analyze_list(fruits, "fruits")
    analyze_list(temperatures, "temperatures")
    analyze_list(mixed_data, "mixed_data")
    
    return fruits, temperatures, mixed_data, nested_lists

# Run Exercise 1
fruits, temps, mixed, nested = exercise_1_list_basics()
```

### Exercise 2: List Indexing and Slicing

```python
def exercise_2_indexing_slicing():
    """Exercise 2: Master list indexing and slicing."""
    
    print("
🔍 Exercise 2: Indexing & Slicing")
    print("=" * 35)
    
    # Sample data
    alphabet = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    numbers = list(range(0, 101, 5))  # 0, 5, 10, ..., 100
    
    print(f"Working with alphabet: {alphabet[:10]}... (26 letters)")
    print(f"Working with numbers: {numbers[:10]}... ({len(numbers)} numbers)")
    
    # Basic indexing
    print("
🎯 Basic Indexing:")
    print(f"   First letter: alphabet[0] = {alphabet[0]}")
    print(f"   Last letter: alphabet[-1] = {alphabet[-1]}")
    print(f"   10th letter: alphabet[9] = {alphabet[9]}")
    print(f"   3rd from end: alphabet[-3] = {alphabet[-3]}")
    
    # Basic slicing
    print("
✂️  Basic Slicing:")
    print(f"   First 5 letters: alphabet[:5] = {alphabet[:5]}")
    print(f"   Last 5 letters: alphabet[-5:] = {alphabet[-5:]}")
    print(f"   Middle section: alphabet[10:16] = {alphabet[10:16]}")
    print(f"   Every other: alphabet[::2] = {alphabet[::2][:10]}...")
    
    # Advanced slicing patterns
    print("
🚀 Advanced Slicing:")
    
    # Reverse operations
    print(f"   Reversed: alphabet[::-1] = {alphabet[::-1][:10]}...")
    print(f"   Every 3rd: alphabet[::3] = {alphabet[::3]}")
    print(f"   Reverse every 2nd: alphabet[::-2] = {alphabet[::-2][:10]}...")
    
    # Practical slicing examples
    print("
💼 Practical Examples:")
    
    # Get vowels (approximate positions)
    vowel_positions = [0, 4, 8, 14, 20]  # A, E, I, O, U
    vowels = [alphabet[i] for i in vowel_positions]
    print(f"   Vowels: {vowels}")
    
    # Get even numbers
    even_numbers = [num for num in numbers if num % 2 == 0][:10]
    print(f"   First 10 even numbers: {even_numbers}")
    
    # Split list into chunks
    chunk_size = 5
    chunks = [numbers[i:i+chunk_size] for i in range(0, len(numbers), chunk_size)]
    print(f"   First 3 chunks of {chunk_size}: {chunks[:3]}")
    
    return alphabet, numbers

# Run Exercise 2
alphabet, numbers = exercise_2_indexing_slicing()
```

### Exercise 3: List Methods and Manipulation

```python
def exercise_3_list_methods():
    """Exercise 3: Master list methods and manipulation."""
    
    print("
🛠️  Exercise 3: List Methods")
    print("=" * 30)
    
    # Start with a shopping cart
    shopping_cart = ["apples", "bread", "milk"]
    print(f"Initial cart: {shopping_cart}")
    
    # Adding items
    print("
➕ Adding Items:")
    shopping_cart.append("cheese")
    print(f"   After append('cheese'): {shopping_cart}")
    
    shopping_cart.insert(1, "bananas")
    print(f"   After insert(1, 'bananas'): {shopping_cart}")
    
    shopping_cart.extend(["yogurt", "eggs", "butter"])
    print(f"   After extend([...]): {shopping_cart}")
    
    # Removing items
    print("
➖ Removing Items:")
    removed_item = shopping_cart.pop()
    print(f"   pop() removed: {removed_item}, cart: {shopping_cart}")
    
    shopping_cart.remove("bread")
    print(f"   After remove('bread'): {shopping_cart}")
    
    deleted_item = shopping_cart.pop(2)
    print(f"   pop(2) removed: {deleted_item}, cart: {shopping_cart}")
    
    # Finding and counting
    print("
🔍 Finding Items:")
    if "milk" in shopping_cart:
        milk_index = shopping_cart.index("milk")
        print(f"   'milk' found at index: {milk_index}")
    
    # Add duplicates for counting
    shopping_cart.extend(["apples", "apples"])
    apple_count = shopping_cart.count("apples")
    print(f"   'apples' appears {apple_count} times")
    print(f"   Current cart: {shopping_cart}")
    
    # Organizing the cart
    print("
📋 Organizing Cart:")
    shopping_cart.sort()
    print(f"   After sort(): {shopping_cart}")
    
    shopping_cart.reverse()
    print(f"   After reverse(): {shopping_cart}")
    
    # Creating organized lists
    cart_copy = shopping_cart.copy()
    cart_copy.sort()
    unique_items = list(set(cart_copy))  # Remove duplicates
    
    print(f"   Sorted copy: {cart_copy}")
    print(f"   Unique items: {unique_items}")
    
    # Clear the cart
    shopping_cart.clear()
    print(f"   After clear(): {shopping_cart}")
    
    return cart_copy, unique_items

# Run Exercise 3
cart, unique = exercise_3_list_methods()
```

### Exercise 4: List Comprehensions

```python
def exercise_4_list_comprehensions():
    """Exercise 4: Master list comprehensions."""
    
    print("
🚀 Exercise 4: List Comprehensions")
    print("=" * 35)
    
    # Basic comprehensions
    print("🔧 Basic Comprehensions:")
    
    # Simple transformations
    numbers = list(range(1, 11))
    squares = [x**2 for x in numbers]
    cubes = [x**3 for x in numbers]
    
    print(f"   Numbers: {numbers}")
    print(f"   Squares: {squares}")
    print(f"   Cubes: {cubes[:5]}... (showing first 5)")
    
    # String operations
    words = ["hello", "world", "python", "programming"]
    uppercase = [word.upper() for word in words]
    lengths = [len(word) for word in words]
    
    print(f"
   Words: {words}")
    print(f"   Uppercase: {uppercase}")
    print(f"   Lengths: {lengths}")
    
    # Conditional comprehensions
    print("
🎯 Conditional Comprehensions:")
    
    # Filtering
    even_numbers = [x for x in numbers if x % 2 == 0]
    long_words = [word for word in words if len(word) > 5]
    
    print(f"   Even numbers: {even_numbers}")
    print(f"   Long words: {long_words}")
    
    # Conditional expressions
    number_types = ["even" if x % 2 == 0 else "odd" for x in numbers]
    print(f"   Number types: {number_types}")
    
    # Nested comprehensions
    print("
🎭 Nested Comprehensions:")
    
    # Matrix operations
    matrix = [[i*j for j in range(1, 4)] for i in range(1, 4)]
    print(f"   Multiplication table (3x3): {matrix}")
    
    # Flattening nested lists
    nested = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    flattened = [item for sublist in nested for item in sublist]
    print(f"   Nested: {nested}")
    print(f"   Flattened: {flattened}")
    
    # Advanced comprehensions
    print("
🏆 Advanced Comprehensions:")
    
    # Working with multiple lists
    names = ["Alice", "Bob", "Charlie"]
    ages = [25, 30, 35]
    combined = [f"{name} is {age} years old" for name, age in zip(names, ages)]
    print(f"   Combined info: {combined}")
    
    # Filtering with functions
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True
    
    primes = [x for x in range(2, 31) if is_prime(x)]
    print(f"   Prime numbers (2-30): {primes}")
    
    # Complex transformations
    data = [1, 2, 3, 4, 5]
    complex_transform = [x**2 if x % 2 == 0 else x**3 for x in data]
    print(f"   Complex transform: {complex_transform}")
    
    return squares, primes, matrix

# Run Exercise 4
squares, primes, matrix = exercise_4_list_comprehensions()
```

---

## 📦 Section 2: Tuples - Immutable Sequences

### Understanding Tuples

Tuples are immutable sequences - once created, their contents cannot be changed. They're perfect for fixed data and function returns.

```python
def tuple_fundamentals():
    """Explore the basics of Python tuples."""
    
    print("
📦 Tuple Fundamentals")
    print("=" * 25)
    
    # Creating tuples
    empty_tuple = ()
    single_item = (42,)  # Note the comma!
    coordinates = (10, 20)
    rgb_color = (255, 128, 0)
    mixed_tuple = (1, "hello", 3.14, True)
    
    print("Tuple Creation:")
    print(f"  Empty tuple: {empty_tuple}")
    print(f"  Single item: {single_item} (note the comma!)")
    print(f"  Coordinates: {coordinates}")
    print(f"  RGB color: {rgb_color}")
    print(f"  Mixed tuple: {mixed_tuple}")
    
    # Tuple properties
    print(f"
Tuple Properties:")
    print(f"  Length: {len(coordinates)}")
    print(f"  Type: {type(coordinates)}")
    print(f"  Immutable: Cannot change after creation")
    
    # Tuple packing and unpacking
    print(f"
📤 Packing and Unpacking:")
    
    # Packing
    point = 100, 200  # Tuple packing (parentheses optional)
    print(f"  Packed point: {point}")
    
    # Unpacking
    x, y = point
    print(f"  Unpacked: x={x}, y={y}")
    
    # Multiple assignment
    name, age, city = "Alice", 30, "New York"
    person_info = (name, age, city)
    print(f"  Person info: {person_info}")
    
    return coordinates, rgb_color, person_info

# Run fundamentals
coords, color, person = tuple_fundamentals()
```

### Exercise 5: Tuple Operations and Usage

```python
def exercise_5_tuple_operations():
    """Exercise 5: Master tuple operations and practical usage."""
    
    print("
🎯 Exercise 5: Tuple Operations")
    print("=" * 32)
    
    # Working with coordinates
    print("📍 Coordinate System:")
    
    points = [
        (0, 0),      # Origin
        (3, 4),      # Point A
        (-2, 1),     # Point B
        (5, -3)      # Point C
    ]
    
    print(f"   Points: {points}")
    
    # Calculate distances from origin
    def distance_from_origin(point):
        x, y = point
        return (x**2 + y**2)**0.5
    
    distances = [distance_from_origin(point) for point in points]
    
    for i, (point, dist) in enumerate(zip(points, distances)):
        print(f"   Point {i}: {point} -> Distance: {dist:.2f}")
    
    # Working with RGB colors
    print("
🎨 Color Processing:")
    
    colors = [
        ("red", 255, 0, 0),
        ("green", 0, 255, 0),
        ("blue", 0, 0, 255),
        ("yellow", 255, 255, 0),
        ("purple", 128, 0, 128)
    ]
    
    print("   Color data:")
    for color_data in colors:
        name, r, g, b = color_data
        hex_color = f"#{r:02x}{g:02x}{b:02x}"
        brightness = (r + g + b) // 3
        print(f"     {name}: RGB{(r,g,b)} = {hex_color} (brightness: {brightness})")
    
    # Function returns with tuples
    print("
🔧 Function Returns:")
    
    def get_statistics(numbers):
        """Return multiple statistics as a tuple."""
        if not numbers:
            return 0, 0, 0, 0  # count, sum, min, max
        
        return (
            len(numbers),
            sum(numbers),
            min(numbers),
            max(numbers)
        )
    
    def divide_with_remainder(dividend, divisor):
        """Return quotient and remainder."""
        return dividend // divisor, dividend % divisor
    
    test_numbers = [1, 5, 3, 9, 2, 8, 4]
    count, total, minimum, maximum = get_statistics(test_numbers)
    
    print(f"   Numbers: {test_numbers}")
    print(f"   Statistics: count={count}, sum={total}, min={minimum}, max={maximum}")
    
    quotient, remainder = divide_with_remainder(17, 5)
    print(f"   17 ÷ 5 = {quotient} remainder {remainder}")
    
    # Named tuples (advanced)
    print("
🏷️  Named Tuples:")
    
    from collections import namedtuple
    
    # Define named tuple types
    Point = namedtuple('Point', ['x', 'y'])
    Person = namedtuple('Person', ['name', 'age', 'city'])
    
    # Create instances
    p1 = Point(3, 4)
    p2 = Point(-1, 2)
    
    alice = Person("Alice", 30, "New York")
    bob = Person("Bob", 25, "San Francisco")
    
    print(f"   Point 1: {p1} -> x={p1.x}, y={p1.y}")
    print(f"   Point 2: {p2} -> x={p2.x}, y={p2.y}")
    print(f"   Alice: {alice} -> name={alice.name}, age={alice.age}")
    print(f"   Bob: {bob} -> city={bob.city}")
    
    return points, colors, (count, total, minimum, maximum)

# Run Exercise 5
points, colors, stats = exercise_5_tuple_operations()
```

---

## 🗂️ Section 3: Dictionaries - Key-Value Mappings

### Understanding Dictionaries

Dictionaries store data as key-value pairs, providing fast lookup and flexible data organization.

```python
def dictionary_fundamentals():
    """Explore the basics of Python dictionaries."""
    
    print("
🗂️ Dictionary Fundamentals")
    print("=" * 30)
    
    # Creating dictionaries
    empty_dict = {}
    student = {
        "name": "Alice Johnson",
        "age": 20,
        "major": "Computer Science",
        "gpa": 3.8
    }
    
    # Alternative creation methods
    from_pairs = dict([("a", 1), ("b", 2), ("c", 3)])
    from_keywords = dict(x=10, y=20, z=30)
    
    print("Dictionary Creation:")
    print(f"  Empty dict: {empty_dict}")
    print(f"  Student: {student}")
    print(f"  From pairs: {from_pairs}")
    print(f"  From keywords: {from_keywords}")
    
    # Accessing values
    print(f"
Accessing Values:")
    print(f"  Student name: {student['name']}")
    print(f"  Student age: {student.get('age')}")
    print(f"  GPA with default: {student.get('graduation_year', 'Not set')}")
    
    # Dictionary properties
    print(f"
Dictionary Properties:")
    print(f"  Length: {len(student)} key-value pairs")
    print(f"  Keys: {list(student.keys())}")
    print(f"  Values: {list(student.values())}")
    print(f"  Items: {list(student.items())}")
    
    return student, from_pairs

# Run fundamentals
student, pairs = dictionary_fundamentals()
```

### Exercise 6: Dictionary Operations

```python
def exercise_6_dictionary_operations():
    """Exercise 6: Master dictionary operations."""
    
    print("
🔧 Exercise 6: Dictionary Operations")
    print("=" * 37)
    
    # Creating a student database
    students = {
        "S001": {
            "name": "Alice Johnson",
            "age": 20,
            "courses": ["Math", "Physics", "CS"],
            "grades": {"Math": 85, "Physics": 92, "CS": 88}
        },
        "S002": {
            "name": "Bob Smith", 
            "age": 19,
            "courses": ["Chemistry", "Biology", "Math"],
            "grades": {"Chemistry": 78, "Biology": 84, "Math": 90}
        }
    }
    
    print("👥 Student Database:")
    for student_id, info in students.items():
        print(f"   {student_id}: {info['name']} ({info['age']} years old)")
    
    # Adding and modifying data
    print("
✏️  Adding and Modifying:")
    
    # Add new student
    students["S003"] = {
        "name": "Carol Davis",
        "age": 21,
        "courses": ["Art", "History"],
        "grades": {"Art": 95, "History": 87}
    }
    
    # Update existing student
    students["S001"]["age"] = 21
    students["S001"]["grades"]["English"] = 91
    students["S001"]["courses"].append("English")
    
    print(f"   Added new student S003")
    print(f"   Updated S001 age and added English course")
    
    # Dictionary methods
    print("
🛠️  Dictionary Methods:")
    
    # Get all student names
    names = [info["name"] for info in students.values()]
    print(f"   All names: {names}")
    
    # Check if key exists
    if "S004" in students:
        print("   S004 exists")
    else:
        print("   S004 does not exist")
    
    # Get with default
    s004_info = students.get("S004", {"name": "Unknown", "age": 0})
    print(f"   S004 info (with default): {s004_info}")
    
    # Pop operations
    backup_students = students.copy()
    removed_student = backup_students.pop("S003", None)
    print(f"   Removed student: {removed_student['name']}")
    
    # Update and merge
    new_grades = {"S001": {"Physics": 95}, "S002": {"Math": 93}}
    
    for student_id, grade_updates in new_grades.items():
        if student_id in students:
            students[student_id]["grades"].update(grade_updates)
    
    print(f"   Updated grades for multiple students")
    
    return students

# Run Exercise 6
student_db = exercise_6_dictionary_operations()
```

### Exercise 7: Advanced Dictionary Techniques

```python
def exercise_7_advanced_dictionaries():
    """Exercise 7: Advanced dictionary techniques."""
    
    print("
🚀 Exercise 7: Advanced Dictionaries")
    print("=" * 37)
    
    # Dictionary comprehensions
    print("🧠 Dictionary Comprehensions:")
    
    # Basic comprehension
    squares_dict = {x: x**2 for x in range(1, 6)}
    print(f"   Squares: {squares_dict}")
    
    # Conditional comprehension
    even_squares = {x: x**2 for x in range(1, 11) if x % 2 == 0}
    print(f"   Even squares: {even_squares}")
    
    # From two lists
    fruits = ["apple", "banana", "cherry"]
    prices = [0.50, 0.30, 0.80]
    fruit_prices = {fruit: price for fruit, price in zip(fruits, prices)}
    print(f"   Fruit prices: {fruit_prices}")
    
    # Transform existing dictionary
    celsius_temps = {"morning": 20, "noon": 35, "evening": 25}
    fahrenheit_temps = {time: (temp * 9/5) + 32 for time, temp in celsius_temps.items()}
    print(f"   Celsius: {celsius_temps}")
    print(f"   Fahrenheit: {fahrenheit_temps}")
    
    # Nested dictionaries and data structures
    print("
🏗️  Nested Data Structures:")
    
    inventory = {
        "electronics": {
            "laptops": {"dell": 5, "hp": 3, "apple": 2},
            "phones": {"iphone": 10, "samsung": 8, "google": 4}
        },
        "books": {
            "fiction": {"novels": 15, "mystery": 8},
            "non_fiction": {"science": 12, "history": 6}
        }
    }
    
    print("   Inventory structure:")
    for category, subcategories in inventory.items():
        print(f"     {category}:")
        for subcat, items in subcategories.items():
            print(f"       {subcat}: {items}")
    
    # Access nested data
    laptop_count = sum(inventory["electronics"]["laptops"].values())
    total_books = sum(sum(subcat.values()) for subcat in inventory["books"].values())
    
    print(f"   Total laptops: {laptop_count}")
    print(f"   Total books: {total_books}")
    
    # Default dictionaries
    print("
🔧 Default Dictionaries:")
    
    from collections import defaultdict, Counter
    
    # Group words by length
    words = ["python", "programming", "is", "fun", "and", "powerful"]
    
    word_groups = defaultdict(list)
    for word in words:
        word_groups[len(word)].append(word)
    
    print(f"   Words grouped by length:")
    for length, word_list in sorted(word_groups.items()):
        print(f"     {length} letters: {word_list}")
    
    # Count characters
    text = "hello world"
    char_count = Counter(text)
    print(f"   Character count in '{text}': {dict(char_count)}")
    
    # Most common elements
    numbers = [1, 2, 3, 2, 1, 3, 2, 4, 2]
    number_count = Counter(numbers)
    most_common = number_count.most_common(3)
    print(f"   Most common numbers: {most_common}")
    
    return inventory, dict(word_groups), dict(char_count)

---

## 🎭 Section 4: Sets - Unique Collections

### Understanding Sets

Sets are unordered collections of unique elements, perfect for membership testing and mathematical operations.

```python
def set_fundamentals():
    """Explore the basics of Python sets."""
    
    print("\n🎭 Set Fundamentals")
    print("=" * 20)
    
    # Creating sets
    empty_set = set()  # Note: {} creates an empty dict, not set
    numbers = {1, 2, 3, 4, 5}
    mixed_set = {1, "hello", 3.14, True}
    
    # From lists (removes duplicates)
    list_with_dupes = [1, 2, 2, 3, 3, 3, 4]
    unique_numbers = set(list_with_dupes)
    
    print("Set Creation:")
    print(f"  Empty set: {empty_set}")
    print(f"  Numbers: {numbers}")
    print(f"  Mixed set: {mixed_set}")
    print(f"  From list: {list_with_dupes} -> {unique_numbers}")
    
    # Set properties
    print(f"\nSet Properties:")
    print(f"  Length: {len(numbers)}")
    print(f"  Type: {type(numbers)}")
    print(f"  Unordered: No indexing allowed")
    print(f"  Unique elements only")
    
    # Membership testing (very fast)
    print(f"\nMembership Testing:")
    print(f"  3 in numbers: {3 in numbers}")
    print(f"  10 in numbers: {10 in numbers}")
    
    return numbers, unique_numbers

# Run fundamentals
numbers_set, unique_set = set_fundamentals()
```

### Exercise 8: Set Operations

```python
def exercise_8_set_operations():
    """Exercise 8: Master set operations."""
    
    print("\n🔧 Exercise 8: Set Operations")
    print("=" * 31)
    
    # Create sample sets
    python_students = {"Alice", "Bob", "Charlie", "Diana", "Eve"}
    java_students = {"Bob", "Charlie", "Frank", "Grace", "Henry"}
    cpp_students = {"Alice", "Charlie", "Grace", "Ivan", "Jack"}
    
    print("👥 Student Sets:")
    print(f"   Python: {python_students}")
    print(f"   Java: {java_students}")
    print(f"   C++: {cpp_students}")
    
    # Set operations
    print("\n🔄 Set Operations:")
    
    # Union (students taking any course)
    all_students = python_students | java_students | cpp_students
    # Alternative: all_students = python_students.union(java_students, cpp_students)
    print(f"   All students (union): {all_students}")
    print(f"   Total unique students: {len(all_students)}")
    
    # Intersection (students in multiple courses)
    python_and_java = python_students & java_students
    all_three_courses = python_students & java_students & cpp_students
    
    print(f"   Python AND Java: {python_and_java}")
    print(f"   All three courses: {all_three_courses}")
    
    # Difference (students in one course but not another)
    only_python = python_students - java_students - cpp_students
    only_java = java_students - python_students - cpp_students
    
    print(f"   Only Python: {only_python}")
    print(f"   Only Java: {only_java}")
    
    # Symmetric difference (students in exactly one of two courses)
    python_xor_java = python_students ^ java_students
    print(f"   Python XOR Java: {python_xor_java}")
    
    # Set relationships
    print("\n🔍 Set Relationships:")
    
    advanced_python = {"Alice", "Charlie"}
    beginner_java = {"Frank", "Henry"}
    
    print(f"   Advanced Python: {advanced_python}")
    print(f"   Is subset of Python students: {advanced_python.issubset(python_students)}")
    print(f"   Python students is superset: {python_students.issuperset(advanced_python)}")
    
    print(f"   Beginner Java: {beginner_java}")
    print(f"   Disjoint with Python: {beginner_java.isdisjoint(python_students)}")
    
    # Practical applications
    print("\n💼 Practical Applications:")
    
    # Remove duplicates from list
    email_list = ["alice@email.com", "bob@email.com", "alice@email.com", 
                  "charlie@email.com", "bob@email.com", "diana@email.com"]
    unique_emails = list(set(email_list))
    
    print(f"   Email list: {len(email_list)} emails")
    print(f"   Unique emails: {len(unique_emails)} emails")
    print(f"   Duplicates removed: {len(email_list) - len(unique_emails)}")
    
    # Find common interests
    alice_interests = {"python", "machine_learning", "data_science", "chess"}
    bob_interests = {"java", "web_development", "chess", "photography"}
    charlie_interests = {"python", "chess", "music", "travel"}
    
    common_to_all = alice_interests & bob_interests & charlie_interests
    popular_interests = alice_interests | bob_interests | charlie_interests
    
    print(f"   Common interests: {common_to_all}")
    print(f"   All interests: {popular_interests}")
    
    return all_students, python_and_java, unique_emails

# Run Exercise 8
all_students, multi_course, emails = exercise_8_set_operations()
```

### Exercise 9: Set Methods and Modifications

```python
def exercise_9_set_modifications():
    """Exercise 9: Set methods and modifications."""
    
    print("\n⚙️  Exercise 9: Set Modifications")
    print("=" * 33)
    
    # Working with a dynamic set
    active_users = {"user1", "user2", "user3"}
    print(f"Initial active users: {active_users}")
    
    # Adding elements
    print("\n➕ Adding Elements:")
    active_users.add("user4")
    print(f"   After add('user4'): {active_users}")
    
    new_users = {"user5", "user6", "user7"}
    active_users.update(new_users)
    print(f"   After update({new_users}): {active_users}")
    
    # Adding from different iterables
    more_users = ["user8", "user9"]
    active_users.update(more_users)
    print(f"   After update from list: {active_users}")
    
    # Removing elements
    print("\n➖ Removing Elements:")
    
    # Remove (raises error if not found)
    active_users.remove("user1")
    print(f"   After remove('user1'): {active_users}")
    
    # Discard (no error if not found)
    active_users.discard("user999")  # Doesn't exist, no error
    active_users.discard("user2")
    print(f"   After discard operations: {active_users}")
    
    # Pop (removes arbitrary element)
    removed_user = active_users.pop()
    print(f"   Pop removed: {removed_user}, remaining: {active_users}")
    
    # Set operations with modification
    print("\n🔄 Modifying Set Operations:")
    
    online_users = {"user3", "user4", "user5", "user10"}
    offline_users = {"user6", "user7", "user8"}
    
    print(f"   Active: {active_users}")
    print(f"   Online: {online_users}")
    print(f"   Offline: {offline_users}")
    
    # Intersection update (keep only common elements)
    active_online = active_users.copy()
    active_online.intersection_update(online_users)
    print(f"   Active AND online: {active_online}")
    
    # Difference update (remove elements found in other set)
    active_not_offline = active_users.copy()
    active_not_offline.difference_update(offline_users)
    print(f"   Active but not offline: {active_not_offline}")
    
    # Symmetric difference update
    active_xor_online = active_users.copy()
    active_xor_online.symmetric_difference_update(online_users)
    print(f"   Active XOR online: {active_xor_online}")
    
    # Practical example: Managing permissions
    print("\n🔐 Permission Management:")
    
    admin_permissions = {"read", "write", "delete", "admin"}
    user_permissions = {"read", "write"}
    guest_permissions = {"read"}
    
    # User tries to get admin permissions
    user_trying_admin = user_permissions.copy()
    attempted_permissions = {"read", "write", "delete", "admin"}
    
    # Grant only allowed permissions
    granted = user_permissions & attempted_permissions
    denied = attempted_permissions - user_permissions
    
    print(f"   User has: {user_permissions}")
    print(f"   User requested: {attempted_permissions}")
    print(f"   Granted: {granted}")
    print(f"   Denied: {denied}")
    
    # Clear all permissions
    temp_permissions = user_permissions.copy()
    temp_permissions.clear()
    print(f"   After clear(): {temp_permissions}")
    
    return active_users, granted, denied

# Run Exercise 9
users, granted_perms, denied_perms = exercise_9_set_modifications()
```

---

## 🏗️ Section 5: Advanced Data Structure Techniques

### Exercise 10: Combining Data Structures

```python
def exercise_10_combined_structures():
    """Exercise 10: Combine different data structures effectively."""
    
    print("\n🏗️ Exercise 10: Combined Data Structures")
    print("=" * 42)
    
    # Create a comprehensive student management system
    print("🎓 Student Management System:")
    
    # Main data structure: dict of dicts with lists and sets
    university = {
        "students": {},
        "courses": {},
        "enrollments": {},
        "grades": {}
    }
    
    # Add students
    students_data = [
        ("S001", "Alice Johnson", 20, {"python", "math", "physics"}),
        ("S002", "Bob Smith", 19, {"java", "database", "math"}),
        ("S003", "Carol Davis", 21, {"python", "ai", "statistics"}),
        ("S004", "David Wilson", 20, {"web_dev", "javascript", "database"})
    ]
    
    for student_id, name, age, interests in students_data:
        university["students"][student_id] = {
            "name": name,
            "age": age,
            "interests": interests,  # Set for fast lookup
            "enrolled_courses": [],  # List to maintain order
            "completed_courses": set(),  # Set for fast membership testing
            "grades": {}  # Dict for subject-grade mapping
        }
    
    # Add courses
    courses_data = [
        ("CS101", "Intro to Programming", ["python"], {"S001", "S003"}),
        ("CS201", "Data Structures", ["python", "algorithms"], {"S001", "S003"}),
        ("CS102", "Database Systems", ["sql", "database"], {"S002", "S004"}),
        ("MATH101", "Calculus", ["mathematics"], {"S001", "S002"})
    ]
    
    for course_id, course_name, topics, enrolled_students in courses_data:
        university["courses"][course_id] = {
            "name": course_name,
            "topics": topics,  # List of topics
            "enrolled_students": enrolled_students,  # Set of student IDs
            "max_capacity": 30,
            "prerequisites": set()  # Set of required course IDs
        }
        
        # Update student enrollment
        for student_id in enrolled_students:
            if student_id in university["students"]:
                university["students"][student_id]["enrolled_courses"].append(course_id)
    
    # Display the system
    print("\n   Students:")
    for student_id, info in university["students"].items():
        print(f"     {student_id}: {info['name']} (age {info['age']})")
        print(f"       Interests: {info['interests']}")
        print(f"       Enrolled: {info['enrolled_courses']}")
    
    print("\n   Courses:")
    for course_id, info in university["courses"].items():
        print(f"     {course_id}: {info['name']}")
        print(f"       Topics: {info['topics']}")
        print(f"       Students: {info['enrolled_students']}")
    
    # Advanced queries using combined structures
    print("\n🔍 Advanced Queries:")
    
    # Find students interested in Python
    python_interested = {
        student_id: info["name"] 
        for student_id, info in university["students"].items()
        if "python" in info["interests"]
    }
    print(f"   Students interested in Python: {python_interested}")
    
    # Find courses with low enrollment
    low_enrollment = [
        (course_id, len(info["enrolled_students"]))
        for course_id, info in university["courses"].items()
        if len(info["enrolled_students"]) < 3
    ]
    print(f"   Low enrollment courses: {low_enrollment}")
    
    # Find common interests between students
    all_interests = [info["interests"] for info in university["students"].values()]
    common_interests = set.intersection(*all_interests) if all_interests else set()
    print(f"   Common interests: {common_interests}")
    
    # Create course recommendation system
    print("\n💡 Course Recommendations:")
    
    def recommend_courses(student_id):
        """Recommend courses based on student interests."""
        if student_id not in university["students"]:
            return []
        
        student_interests = university["students"][student_id]["interests"]
        enrolled_courses = set(university["students"][student_id]["enrolled_courses"])
        
        recommendations = []
        
        for course_id, course_info in university["courses"].items():
            if course_id in enrolled_courses:
                continue  # Already enrolled
            
            # Check if course topics match student interests
            course_topics = set(course_info["topics"])
            if student_interests & course_topics:  # Intersection
                match_score = len(student_interests & course_topics)
                recommendations.append((course_id, course_info["name"], match_score))
        
        # Sort by match score (descending)
        recommendations.sort(key=lambda x: x[2], reverse=True)
        return recommendations
    
    # Get recommendations for each student
    for student_id, student_info in university["students"].items():
        recs = recommend_courses(student_id)
        print(f"   {student_info['name']}:")
        for course_id, course_name, score in recs[:2]:  # Top 2 recommendations
            print(f"     - {course_name} (match score: {score})")
    
    return university

# Run Exercise 10
university_system = exercise_10_combined_structures()
```

### Exercise 11: Performance and Memory Optimization

```python
def exercise_11_performance_optimization():
    """Exercise 11: Optimize data structure performance."""
    
    print("\n⚡ Exercise 11: Performance Optimization")
    print("=" * 42)
    
    import time
    import sys
    from collections import deque, defaultdict
    
    # Performance comparison
    print("🏃 Performance Comparisons:")
    
    # List vs Set membership testing
    def compare_membership_testing():
        """Compare list vs set for membership testing."""
        
        # Create test data
        large_list = list(range(10000))
        large_set = set(range(10000))
        test_values = [500, 5000, 9999, 15000]  # Mix of present and absent
        
        print("\n   Membership Testing (10,000 items):")
        
        # Test list membership
        start_time = time.time()
        list_results = []
        for _ in range(1000):  # Repeat for measurable time
            for val in test_values:
                list_results.append(val in large_list)
        list_time = time.time() - start_time
        
        # Test set membership
        start_time = time.time()
        set_results = []
        for _ in range(1000):
            for val in test_values:
                set_results.append(val in large_set)
        set_time = time.time() - start_time
        
        print(f"     List membership: {list_time:.4f} seconds")
        print(f"     Set membership: {set_time:.4f} seconds")
        print(f"     Set is {list_time/set_time:.1f}x faster")
        
        return list_time, set_time
    
    list_time, set_time = compare_membership_testing()
    
    # Memory usage comparison
    def compare_memory_usage():
        """Compare memory usage of different structures."""
        
        print("\n   Memory Usage Comparison:")
        
        # Create same data in different structures
        data = list(range(1000))
        
        list_size = sys.getsizeof(data)
        tuple_data = tuple(data)
        tuple_size = sys.getsizeof(tuple_data)
        set_data = set(data)
        set_size = sys.getsizeof(set_data)
        dict_data = {i: i for i in data}
        dict_size = sys.getsizeof(dict_data)
        
        print(f"     List (1000 items): {list_size} bytes")
        print(f"     Tuple (1000 items): {tuple_size} bytes")
        print(f"     Set (1000 items): {set_size} bytes") 
        print(f"     Dict (1000 items): {dict_size} bytes")
        
        return list_size, tuple_size, set_size, dict_size
    
    sizes = compare_memory_usage()
    
    # Efficient data structure choices
    print("\n🎯 Efficient Structure Choices:")
    
    # Use deque for frequent insertions/deletions at ends
    def demonstrate_deque():
        """Show when to use deque vs list."""
        
        print("\n   Deque vs List for Queue Operations:")
        
        # List as queue (inefficient)
        queue_list = []
        start_time = time.time()
        for i in range(10000):
            queue_list.append(i)
            if len(queue_list) > 100:
                queue_list.pop(0)  # Slow operation for lists
        list_queue_time = time.time() - start_time
        
        # Deque as queue (efficient)
        queue_deque = deque()
        start_time = time.time()
        for i in range(10000):
            queue_deque.append(i)
            if len(queue_deque) > 100:
                queue_deque.popleft()  # Fast operation for deques
        deque_queue_time = time.time() - start_time
        
        print(f"     List as queue: {list_queue_time:.4f} seconds")
        print(f"     Deque as queue: {deque_queue_time:.4f} seconds")
        print(f"     Deque is {list_queue_time/deque_queue_time:.1f}x faster")
    
    demonstrate_deque()
    
    # Use defaultdict to avoid key checking
    def demonstrate_defaultdict():
        """Show benefits of defaultdict."""
        
        print("\n   Regular Dict vs DefaultDict:")
        
        words = ["apple", "banana", "apple", "cherry", "banana", "apple"] * 100
        
        # Regular dict (with checking)
        start_time = time.time()
        word_count = {}
        for word in words:
            if word in word_count:
                word_count[word] += 1
            else:
                word_count[word] = 1
        regular_time = time.time() - start_time
        
        # DefaultDict (no checking needed)
        start_time = time.time()
        word_count_dd = defaultdict(int)
        for word in words:
            word_count_dd[word] += 1
        defaultdict_time = time.time() - start_time
        
        print(f"     Regular dict: {regular_time:.6f} seconds")
        print(f"     DefaultDict: {defaultdict_time:.6f} seconds")
        print(f"     DefaultDict is {regular_time/defaultdict_time:.1f}x faster")
    
    demonstrate_defaultdict()
    
    # Best practices summary
    print("\n📋 Performance Best Practices:")
    best_practices = [
        "Use sets for membership testing and unique collections",
        "Use tuples for immutable sequences and function returns",
        "Use deque for queue operations (append/popleft)",
        "Use defaultdict to avoid key existence checking",
        "Use list comprehensions instead of explicit loops",
        "Use dict.get() with defaults instead of try/except",
        "Use sets for mathematical operations (union, intersection)",
        "Consider frozenset for immutable sets that can be dict keys"
    ]
    
    for i, practice in enumerate(best_practices, 1):
        print(f"     {i}. {practice}")
    
    return {
        "membership_test": {"list": list_time, "set": set_time},
        "memory_usage": dict(zip(["list", "tuple", "set", "dict"], sizes))
    }

# Run Exercise 11
performance_data = exercise_11_performance_optimization()
```

### Exercise 12: Real-World Data Structure Project

```python
def exercise_12_real_world_project():
    """Exercise 12: Build a real-world application using all data structures."""
    
    print("\n🌍 Exercise 12: Real-World Project")
    print("=" * 35)
    print("Building: Library Management System")
    
    # Library Management System using all data structures
    class LibraryManagementSystem:
        """Complete library system demonstrating all data structures."""
        
        def __init__(self):
            # Books: dict of book_id -> book_info
            self.books = {}
            
            # Members: dict of member_id -> member_info  
            self.members = {}
            
            # Borrowing records: list of tuples for history
            self.borrowing_history = []
            
            # Currently borrowed books: dict of book_id -> (member_id, date)
            self.current_borrowings = {}
            
            # Available books: set of book_ids for fast lookup
            self.available_books = set()
            
            # Genre index: dict of genre -> set of book_ids
            self.genre_index = defaultdict(set)
            
            # Member borrowing count: dict of member_id -> count
            self.member_borrow_count = defaultdict(int)
        
        def add_book(self, book_id, title, author, genre, isbn):
            """Add a new book to the library."""
            book_info = {
                "title": title,
                "author": author,
                "genre": genre,
                "isbn": isbn,
                "total_borrows": 0
            }
            
            self.books[book_id] = book_info
            self.available_books.add(book_id)
            self.genre_index[genre].add(book_id)
            
            print(f"   ✅ Added book: {title} by {author}")
        
        def add_member(self, member_id, name, email, phone):
            """Add a new library member."""
            member_info = {
                "name": name,
                "email": email,
                "phone": phone,
                "join_date": "2025-01-06",  # Simplified
                "borrowed_books": set(),  # Currently borrowed
                "borrowing_history": []   # All past borrowings
            }
            
            self.members[member_id] = member_info
            print(f"   ✅ Added member: {name} ({member_id})")
        
        def borrow_book(self, member_id, book_id):
            """Process book borrowing."""
            # Validation
            if book_id not in self.available_books:
                return f"❌ Book {book_id} is not available"
            
            if member_id not in self.members:
                return f"❌ Member {member_id} not found"
            
            if len(self.members[member_id]["borrowed_books"]) >= 3:
                return f"❌ Member {member_id} has reached borrowing limit"
            
            # Process borrowing
            self.available_books.remove(book_id)
            self.members[member_id]["borrowed_books"].add(book_id)
            
            borrow_date = "2025-01-06"  # Simplified
            self.current_borrowings[book_id] = (member_id, borrow_date)
            
            # Update history and statistics
            borrow_record = (member_id, book_id, borrow_date, None)  # None = not returned
            self.borrowing_history.append(borrow_record)
            self.members[member_id]["borrowing_history"].append(borrow_record)
            
            self.books[book_id]["total_borrows"] += 1
            self.member_borrow_count[member_id] += 1
            
            book_title = self.books[book_id]["title"]
            member_name = self.members[member_id]["name"]
            
            return f"✅ {member_name} borrowed '{book_title}'"
        
        def return_book(self, member_id, book_id):
            """Process book return."""
            if book_id not in self.current_borrowings:
                return f"❌ Book {book_id} is not currently borrowed"
            
            borrower_id, _ = self.current_borrowings[book_id]
            if borrower_id != member_id:
                return f"❌ Book {book_id} was not borrowed by {member_id}"
            
            # Process return
            self.available_books.add(book_id)
            self.members[member_id]["borrowed_books"].remove(book_id)
            del self.current_borrowings[book_id]
            
            # Update history
            return_date = "2025-01-10"  # Simplified
            # Update the last borrowing record
            for i, record in enumerate(self.borrowing_history):
                if record[0] == member_id and record[1] == book_id and record[3] is None:
                    updated_record = (record[0], record[1], record[2], return_date)
                    self.borrowing_history[i] = updated_record
                    break
            
            book_title = self.books[book_id]["title"]
            member_name = self.members[member_id]["name"]
            
            return f"✅ {member_name} returned '{book_title}'"
        
        def search_books(self, **criteria):
            """Search books by various criteria."""
            results = set(self.books.keys())  # Start with all books
            
            for criterion, value in criteria.items():
                if criterion == "genre":
                    results &= self.genre_index.get(value, set())
                elif criterion == "author":
                    author_books = {
                        book_id for book_id, info in self.books.items()
                        if value.lower() in info["author"].lower()
                    }
                    results &= author_books
                elif criterion == "title":
                    title_books = {
                        book_id for book_id, info in self.books.items()
                        if value.lower() in info["title"].lower()
                    }
                    results &= title_books
                elif criterion == "available":
                    if value:
                        results &= self.available_books
                    else:
                        results -= self.available_books
            
            return list(results)
        
        def get_statistics(self):
            """Get library statistics."""
            total_books = len(self.books)
            available_books = len(self.available_books)
            borrowed_books = total_books - available_books
            total_members = len(self.members)
            
            # Most popular books
            popular_books = sorted(
                self.books.items(),
                key=lambda x: x[1]["total_borrows"],
                reverse=True
            )[:3]
            
            # Most active members
            active_members = sorted(
                self.member_borrow_count.items(),
                key=lambda x: x[1],
                reverse=True
            )[:3]
            
            # Genre distribution
            genre_stats = {
                genre: len(book_ids) 
                for genre, book_ids in self.genre_index.items()
            }
            
            return {
                "total_books": total_books,
                "available_books": available_books,
                "borrowed_books": borrowed_books,
                "total_members": total_members,
                "popular_books": popular_books,
                "active_members": active_members,
                "genre_distribution": genre_stats
            }
    
    # Demonstrate the library system
    library = LibraryManagementSystem()
    
    print("\n📚 Setting up library...")
    
    # Add books
    books_to_add = [
        ("B001", "Python Programming", "John Smith", "Programming", "978-1234567890"),
        ("B002", "Data Science Handbook", "Jane Doe", "Programming", "978-1234567891"), 
        ("B003", "Machine Learning", "Alice Johnson", "Programming", "978-1234567892"),
        ("B004", "The Great Gatsby", "F. Scott Fitzgerald", "Fiction", "978-1234567893"),
        ("B005", "1984", "George Orwell", "Fiction", "978-1234567894")
    ]
    
    for book_data in books_to_add:
        library.add_book(*book_data)
    
    # Add members
    members_to_add = [
        ("M001", "Alice Cooper", "alice@email.com", "555-0001"),
        ("M002", "Bob Dylan", "bob@email.com", "555-0002"),
        ("M003", "Carol King", "carol@email.com", "555-0003")
    ]
    
    for member_data in members_to_add:
        library.add_member(*member_data)
    
    print("\n📖 Processing borrowings...")
    
    # Process some borrowings
    borrowing_transactions = [
        ("M001", "B001"),
        ("M001", "B004"),
        ("M002", "B002"),
        ("M003", "B001"),  # Should fail - already borrowed
        ("M002", "B003"),
        ("M003", "B005")
    ]
    
    for member_id, book_id in borrowing_transactions:
        result = library.borrow_book(member_id, book_id)
        print(f"   {result}")
    
    print("\n🔍 Search examples...")
    
    # Search examples
    programming_books = library.search_books(genre="Programming")
    available_fiction = library.search_books(genre="Fiction", available=True)
    python_books = library.search_books(title="Python")
    
    print(f"   Programming books: {programming_books}")
    print(f"   Available fiction: {available_fiction}")
    print(f"   Python books: {python_books}")
    
    print("\n📊 Library statistics:")
    stats = library.get_statistics()
    
    for key, value in stats.items():
        if key in ["popular_books", "active_members"]:
            print(f"   {key.replace('_', ' ').title()}:")
            for item in value:
                if key == "popular_books":
                    book_id, book_info = item
                    print(f"     {book_info['title']} - {book_info['total_borrows']} borrows")
                else:
                    member_id, count = item
                    member_name = library.members[member_id]["name"]
                    print(f"     {member_name} - {count} borrows")
        else:
            print(f"   {key.replace('_', ' ').title()}: {value}")
    
    return library

# Run Exercise 12
library_system = exercise_12_real_world_project()

---

## ✅ Verification Tests

Run the following tests to verify your understanding of data structures:

### Test 1: Comprehensive Data Structure Test

**Type**: Unit Test | **Points**: 20

```python
"""
Comprehensive test suite for Python data structures
Tests all major concepts: lists, tuples, dictionaries, sets
"""

import unittest
from collections import defaultdict, Counter, namedtuple
import sys

class TestDataStructures(unittest.TestCase):
    """Test cases for all Python data structures."""
    
    def setUp(self):
        """Set up test data."""
        self.test_list = [1, 2, 3, 4, 5]
        self.test_tuple = (10, 20, 30)
        self.test_dict = {"a": 1, "b": 2, "c": 3}
        self.test_set = {1, 2, 3, 4, 5}
    
    def test_list_operations(self):
        """Test list operations comprehensively."""
        print("\n🧪 Testing List Operations...")
        
        # Test basic operations
        my_list = [1, 2, 3]
        my_list.append(4)
        self.assertEqual(my_list, [1, 2, 3, 4])
        
        my_list.insert(1, 1.5)
        self.assertEqual(my_list, [1, 1.5, 2, 3, 4])
        
        removed = my_list.pop()
        self.assertEqual(removed, 4)
        self.assertEqual(my_list, [1, 1.5, 2, 3])
        
        # Test slicing
        self.assertEqual(my_list[1:3], [1.5, 2])
        self.assertEqual(my_list[::-1], [3, 2, 1.5, 1])
        
        # Test list comprehensions
        squares = [x**2 for x in range(5)]
        self.assertEqual(squares, [0, 1, 4, 9, 16])
        
        even_squares = [x**2 for x in range(10) if x % 2 == 0]
        self.assertEqual(even_squares, [0, 4, 16, 36, 64])
        
        print("   ✅ List operations test passed!")
    
    def test_tuple_operations(self):
        """Test tuple operations and immutability."""
        print("\n🧪 Testing Tuple Operations...")
        
        # Test tuple creation
        point = (3, 4)
        self.assertEqual(len(point), 2)
        
        # Test unpacking
        x, y = point
        self.assertEqual(x, 3)
        self.assertEqual(y, 4)
        
        # Test immutability
        with self.assertRaises(TypeError):
            point[0] = 5  # Should raise TypeError
        
        # Test tuple as dict key
        points_dict = {(0, 0): "origin", (1, 1): "diagonal"}
        self.assertEqual(points_dict[(0, 0)], "origin")
        
        # Test namedtuple
        Point = namedtuple('Point', ['x', 'y'])
        p = Point(3, 4)
        self.assertEqual(p.x, 3)
        self.assertEqual(p.y, 4)
        
        print("   ✅ Tuple operations test passed!")
    
    def test_dictionary_operations(self):
        """Test dictionary operations comprehensively."""
        print("\n🧪 Testing Dictionary Operations...")
        
        # Test basic operations
        my_dict = {"a": 1, "b": 2}
        my_dict["c"] = 3
        self.assertEqual(my_dict["c"], 3)
        
        # Test get method
        self.assertEqual(my_dict.get("d", 0), 0)
        self.assertEqual(my_dict.get("a"), 1)
        
        # Test dict methods
        self.assertEqual(set(my_dict.keys()), {"a", "b", "c"})
        self.assertEqual(set(my_dict.values()), {1, 2, 3})
        
        # Test dict comprehension
        squares_dict = {x: x**2 for x in range(5)}
        expected = {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
        self.assertEqual(squares_dict, expected)
        
        # Test update and merge
        my_dict.update({"d": 4, "e": 5})
        self.assertIn("d", my_dict)
        self.assertEqual(my_dict["e"], 5)
        
        print("   ✅ Dictionary operations test passed!")
    
    def test_set_operations(self):
        """Test set operations and mathematical operations."""
        print("\n🧪 Testing Set Operations...")
        
        # Test basic operations
        my_set = {1, 2, 3}
        my_set.add(4)
        self.assertIn(4, my_set)
        
        my_set.discard(5)  # Should not raise error
        my_set.remove(1)
        self.assertNotIn(1, my_set)
        
        # Test set operations
        set1 = {1, 2, 3, 4}
        set2 = {3, 4, 5, 6}
        
        # Union
        self.assertEqual(set1 | set2, {1, 2, 3, 4, 5, 6})
        
        # Intersection
        self.assertEqual(set1 & set2, {3, 4})
        
        # Difference
        self.assertEqual(set1 - set2, {1, 2})
        
        # Symmetric difference
        self.assertEqual(set1 ^ set2, {1, 2, 5, 6})
        
        # Test subset/superset
        subset = {1, 2}
        self.assertTrue(subset.issubset(set1))
        self.assertTrue(set1.issuperset(subset))
        
        print("   ✅ Set operations test passed!")
    
    def test_advanced_collections(self):
        """Test advanced collection types."""
        print("\n🧪 Testing Advanced Collections...")
        
        # Test defaultdict
        dd = defaultdict(int)
        dd['a'] += 1
        dd['b'] += 2
        self.assertEqual(dd['a'], 1)
        self.assertEqual(dd['c'], 0)  # Default value
        
        # Test Counter
        counter = Counter(['a', 'b', 'a', 'c', 'b', 'a'])
        self.assertEqual(counter['a'], 3)
        self.assertEqual(counter.most_common(1), [('a', 3)])
        
        print("   ✅ Advanced collections test passed!")
    
    def test_performance_characteristics(self):
        """Test understanding of performance characteristics."""
        print("\n🧪 Testing Performance Understanding...")
        
        # Test membership testing performance understanding
        test_list = list(range(1000))
        test_set = set(range(1000))
        
        # Both should find the element, but set should be faster
        self.assertIn(500, test_list)
        self.assertIn(500, test_set)
        
        # Test memory usage understanding
        list_size = sys.getsizeof([1, 2, 3, 4, 5])
        tuple_size = sys.getsizeof((1, 2, 3, 4, 5))
        
        # Tuple should generally be smaller than list
        self.assertLessEqual(tuple_size, list_size)
        
        print("   ✅ Performance characteristics test passed!")

def practical_application_test():
    """Test practical application of data structures."""
    print("\n🧪 Practical Application Test")
    print("=" * 35)
    
    def analyze_text(text):
        """Analyze text using various data structures."""
        # Use list for maintaining word order
        words = text.lower().split()
        
        # Use set for unique words
        unique_words = set(words)
        
        # Use dict for word counts
        word_count = {}
        for word in words:
            word_count[word] = word_count.get(word, 0) + 1
        
        # Use tuple for results (immutable)
        return (
            len(words),           # Total words
            len(unique_words),    # Unique words
            word_count,           # Word frequency
            words                 # Original word list
        )
    
    # Test with sample text
    sample_text = "Python is great. Python is powerful. Programming in Python is fun."
    total, unique, counts, word_list = analyze_text(sample_text)
    
    print(f"   Text: '{sample_text}'")
    print(f"   Total words: {total}")
    print(f"   Unique words: {unique}")
    print(f"   Most common word: {max(counts.items(), key=lambda x: x[1])}")
    
    # Verify results
    assert total == 11
    assert unique == 7
    assert counts['python'] == 3
    assert counts['is'] == 3
    
    print("   ✅ Text analysis test passed!")
    
    def group_students_by_grade(students_data):
        """Group students by grade using appropriate data structures."""
        # Use defaultdict to group students
        from collections import defaultdict
        grade_groups = defaultdict(list)
        
        # Use set to track unique grades
        all_grades = set()
        
        for student_id, name, grade in students_data:
            grade_groups[grade].append((student_id, name))
            all_grades.add(grade)
        
        return dict(grade_groups), all_grades
    
    # Test student grouping
    students = [
        ("S001", "Alice", "A"),
        ("S002", "Bob", "B"),
        ("S003", "Carol", "A"),
        ("S004", "David", "C"),
        ("S005", "Eve", "B")
    ]
    
    groups, grades = group_students_by_grade(students)
    
    print(f"\n   Student groups:")
    for grade in sorted(grades):
        print(f"     Grade {grade}: {len(groups[grade])} students")
    
    # Verify results
    assert len(groups["A"]) == 2
    assert len(groups["B"]) == 2
    assert len(groups["C"]) == 1
    assert grades == {"A", "B", "C"}
    
    print("   ✅ Student grouping test passed!")
    
    return True

def comprehensive_data_structure_test():
    """Run all data structure tests."""
    print("🧪 Comprehensive Data Structure Tests")
    print("=" * 45)
    
    # Run unittest cases
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestDataStructures)
    
    runner = unittest.TextTestRunner(verbosity=0)
    result = runner.run(suite)
    
    # Run practical tests
    practical_success = practical_application_test()
    
    print("\n📊 Test Results:")
    print(f"   Unit tests run: {result.testsRun}")
    print(f"   Failures: {len(result.failures)}")
    print(f"   Errors: {len(result.errors)}")
    print(f"   Practical tests: {'✅ Passed' if practical_success else '❌ Failed'}")
    
    if result.wasSuccessful() and practical_success:
        print("\n🎉 All data structure tests passed!")
        print("You have mastered Python's core data structures!")
        return True
    else:
        print("\n❌ Some tests failed. Review the concepts and try again.")
        return False

if __name__ == "__main__":
    comprehensive_data_structure_test()
```

---

## 🏆 Challenge

### Challenge: Advanced Data Analytics Platform

**Objective**: Build a comprehensive data analytics platform that demonstrates mastery of all Python data structures.

**Requirements**:

Create a Python program called `data_analytics_platform.py` that implements a complete data analysis system with the following components:

#### 1. Data Ingestion and Storage System

```python
# Required data structures to implement:
class DataAnalyticsPlatform:
    def __init__(self):
        # Lists: For maintaining data insertion order and time series
        self.time_series_data = []
        self.processing_log = []
        
        # Tuples: For immutable data points and configuration
        self.data_schema = ()  # Define your data schema
        self.system_config = ()  # System configuration
        
        # Dictionaries: For fast lookup and structured data
        self.datasets = {}  # dataset_name -> data
        self.metadata = {}  # dataset_name -> metadata
        self.user_sessions = {}  # session_id -> user_data
        
        # Sets: For unique identifiers and fast membership testing
        self.unique_users = set()
        self.processed_datasets = set()
        self.error_codes = set()
```

#### 2. Required Features to Implement

**Feature 1: Multi-format Data Ingestion**
- Support for CSV, JSON, and custom text formats
- Data validation using tuples for schema definition
- Error tracking using sets for unique error codes
- Processing history using lists for chronological order

**Feature 2: Real-time Analytics Engine**
- User behavior tracking (dictionaries for fast user lookup)
- Session management (sets for active sessions)
- Time-series analysis (lists for ordered data)
- Performance metrics (tuples for immutable statistics)

**Feature 3: Advanced Query System**
- Multi-dimensional data filtering
- Aggregation operations (sum, average, count, etc.)
- Group-by operations using defaultdict
- Statistical analysis with Counter

**Feature 4: Data Visualization Preparation**
- Data transformation for charts
- Histogram data preparation
- Correlation analysis
- Trend detection

**Feature 5: Export and Reporting**
- Multiple export formats
- Summary statistics
- Data quality reports
- Performance benchmarks

#### 3. Technical Requirements

**Data Structure Usage Requirements:**
- **Lists**: At least 5 different use cases with justification
- **Tuples**: At least 3 use cases including namedtuple
- **Dictionaries**: At least 4 different patterns including nested dicts
- **Sets**: At least 3 mathematical operations and membership testing
- **Advanced Collections**: defaultdict, Counter, deque

**Performance Requirements:**
- Handle datasets with 10,000+ records
- Sub-second response for basic queries
- Memory-efficient data storage
- Optimized data access patterns

**Code Quality Requirements:**
- Comprehensive docstrings for all methods
- Type hints for function parameters
- Error handling and validation
- Logging and debugging capabilities

#### 4. Sample Implementation Structure

```python
from collections import defaultdict, Counter, namedtuple, deque
from typing import List, Dict, Set, Tuple, Any, Optional
import json
import csv
import time

# Define data structures
DataPoint = namedtuple('DataPoint', ['timestamp', 'user_id', 'action', 'value'])
QueryResult = namedtuple('QueryResult', ['data', 'metadata', 'execution_time'])

class DataAnalyticsPlatform:
    """Advanced data analytics platform showcasing all data structures."""
    
    def __init__(self):
        # Your implementation here
        pass
    
    def ingest_data(self, source: str, data_format: str) -> bool:
        """Ingest data from various sources."""
        # Implementation required
        pass
    
    def query_data(self, dataset: str, filters: Dict[str, Any]) -> QueryResult:
        """Query data with advanced filtering."""
        # Implementation required
        pass
    
    def analyze_trends(self, dataset: str, time_window: str) -> Dict[str, Any]:
        """Perform trend analysis."""
        # Implementation required
        pass
    
    def generate_report(self, datasets: List[str]) -> Dict[str, Any]:
        """Generate comprehensive analytics report."""
        # Implementation required
        pass

# Your challenge: Implement all methods and demonstrate usage
```

#### 5. Demonstration Requirements

Create a comprehensive demo that shows:

1. **Data Loading**: Load at least 3 different datasets
2. **Query Performance**: Demonstrate fast queries using appropriate data structures
3. **Analytics Operations**: Show statistical analysis capabilities
4. **Memory Efficiency**: Prove efficient memory usage
5. **Real-world Scenarios**: Implement realistic business use cases

#### 6. Bonus Features (Extra Credit)

- **Data Caching System**: Implement intelligent caching using LRU cache
- **Parallel Processing**: Use data structures for managing concurrent operations
- **Data Streaming**: Handle real-time data streams
- **Machine Learning Integration**: Prepare data for ML algorithms
- **Web API**: Create REST endpoints for data access

#### 7. Testing Requirements

Create comprehensive tests that verify:
- Data integrity across all operations
- Performance benchmarks for different data sizes
- Memory usage optimization
- Error handling and edge cases
- Concurrent access scenarios

**Success Criteria:**
- All data structures used appropriately and efficiently
- Performance targets met for large datasets
- Comprehensive error handling
- Clean, documented, and maintainable code
- Practical demonstration of real-world analytics scenarios

---

## 💡 Tips and Best Practices

### 🎯 Choosing the Right Data Structure

**Decision Framework:**

1. **Ask These Questions:**
   ```python
   def choose_data_structure():
       questions = {
           "Do you need ordered data?": {
               True: "Consider: list, tuple, dict (Python 3.7+)",
               False: "Consider: set, frozenset"
           },
           "Do you need to modify the data?": {
               True: "Consider: list, dict, set",
               False: "Consider: tuple, frozenset"
           },
           "Do you need fast lookup?": {
               True: "Consider: dict, set",
               False: "Consider: list, tuple"
           },
           "Do you need unique elements?": {
               True: "Consider: set, dict keys",
               False: "Consider: list, tuple"
           }
       }
       return questions
   ```

2. **Performance Characteristics:**
   ```python
   # Time Complexity Cheat Sheet
   operations_complexity = {
       "List": {
           "Access by index": "O(1)",
           "Search": "O(n)",
           "Insert at end": "O(1) amortized",
           "Insert at beginning": "O(n)",
           "Delete": "O(n)"
       },
       "Dict": {
           "Access by key": "O(1) average",
           "Insert": "O(1) average",
           "Delete": "O(1) average",
           "Search": "O(1) average"
       },
       "Set": {
           "Membership test": "O(1) average",
           "Insert": "O(1) average",
           "Delete": "O(1) average",
           "Union/Intersection": "O(len(s) + len(t))"
       },
       "Tuple": {
           "Access by index": "O(1)",
           "Search": "O(n)",
           "Immutable": "No modification operations"
       }
   }
   ```

### 🔧 Performance Optimization Tips

1. **List Optimization:**
   ```python
   # Good: Pre-allocate if you know the size
   data = [None] * 1000
   for i in range(1000):
       data[i] = compute_value(i)
   
   # Good: Use list comprehensions for simple operations
   squares = [x**2 for x in range(1000)]
   
   # Avoid: Growing lists in loops when possible
   # data = []
   # for i in range(1000):
   #     data.append(compute_value(i))  # Multiple reallocations
   ```

2. **Dictionary Optimization:**
   ```python
   # Good: Use dict.get() with default
   count = word_count.get(word, 0) + 1
   
   # Good: Use defaultdict for automatic defaults
   from collections import defaultdict
   word_count = defaultdict(int)
   word_count[word] += 1
   
   # Good: Use dict comprehensions for transformations
   squared = {k: v**2 for k, v in numbers.items()}
   ```

3. **Set Optimization:**
   ```python
   # Good: Use sets for membership testing
   valid_ids = {1, 2, 3, 4, 5}
   if user_id in valid_ids:  # O(1) operation
       process_user(user_id)
   
   # Good: Use set operations for complex logic
   admins = {"alice", "bob"}
   users = {"alice", "charlie", "david"}
   regular_users = users - admins  # Fast set difference
   ```

### 🧠 Memory Management Best Practices

1. **Choose Memory-Efficient Structures:**
   ```python
   # For large datasets with numeric data, consider:
   import array
   numbers = array.array('i', [1, 2, 3, 4, 5])  # More memory efficient
   
   # For large amounts of True/False values:
   import bitarray  # Third-party, very memory efficient
   
   # Use tuples for immutable sequences:
   coordinates = (x, y, z)  # Less memory than [x, y, z]
   ```

2. **Avoid Common Memory Pitfalls:**
   ```python
   # Avoid: Creating unnecessary intermediate lists
   # result = sum([x**2 for x in range(1000000)])  # Creates full list
   
   # Good: Use generators for large datasets
   result = sum(x**2 for x in range(1000000))  # Generator expression
   
   # Avoid: Keeping references to large objects
   # data = load_large_dataset()
   # processed = [process_item(item) for item in data]
   # return processed  # Both data and processed in memory
   
   # Good: Process and discard
   def process_dataset():
       data = load_large_dataset()
       for item in data:
           yield process_item(item)
   ```

### 🎨 Code Style and Readability

1. **Use Meaningful Variable Names:**
   ```python
   # Good
   user_permissions = {"read", "write"}
   active_sessions = {"session1": user_data}
   error_counts = defaultdict(int)
   
   # Avoid
   s = {"read", "write"}
   d = {"session1": user_data}
   c = defaultdict(int)
   ```

2. **Document Complex Data Structures:**
   ```python
   # Good: Clear documentation
   def create_user_profile():
       """Create user profile with nested data structures.
       
       Returns:
           dict: User profile with structure:
               {
                   'personal_info': {
                       'name': str,
                       'age': int,
                       'contacts': [str, ...]  # List of contact methods
                   },
                   'preferences': {
                       'themes': {str, ...},    # Set of preferred themes
                       'languages': [str, ...], # Ordered list of languages
                   },
                   'activity': {
                       'login_times': [datetime, ...],  # Chronological order
                       'session_data': {session_id: session_info, ...}
                   }
               }
       """
   ```

3. **Use Type Hints for Complex Structures:**
   ```python
   from typing import Dict, List, Set, Tuple, Optional
   
   UserProfile = Dict[str, Dict[str, any]]
   
   def process_user_data(
       users: List[UserProfile],
       filters: Dict[str, any],
       options: Optional[Set[str]] = None
   ) -> Tuple[List[UserProfile], Dict[str, int]]:
       """Process user data with type safety."""
       pass
   ```

### 🐛 Common Pitfalls and Solutions

1. **Mutable Default Arguments:**
   ```python
   # Problem: Mutable default argument
   def add_item(item, container=[]):  # Don't do this!
       container.append(item)
       return container
   
   # Solution: Use None and create new object
   def add_item(item, container=None):
       if container is None:
           container = []
       container.append(item)
       return container
   ```

2. **Modifying Lists During Iteration:**
   ```python
   # Problem: Modifying list while iterating
   items = [1, 2, 3, 4, 5]
   for item in items:
       if item % 2 == 0:
           items.remove(item)  # Can skip elements or cause errors
   
   # Solution 1: Iterate backwards
   for i in range(len(items) - 1, -1, -1):
       if items[i] % 2 == 0:
           items.pop(i)
   
   # Solution 2: Create new list
   items = [item for item in items if item % 2 != 0]
   ```

3. **Dictionary Key Errors:**
   ```python
   # Problem: KeyError when key doesn't exist
   # value = my_dict[key]  # Can raise KeyError
   
   # Solution 1: Use get() with default
   value = my_dict.get(key, default_value)
   
   # Solution 2: Check membership first
   if key in my_dict:
       value = my_dict[key]
   
   # Solution 3: Use defaultdict
   from collections import defaultdict
   my_dict = defaultdict(list)  # Automatically creates empty list
   ```

### 🔍 Debugging Data Structures

1. **Inspection Techniques:**
   ```python
   def debug_data_structure(data, name="data"):
       """Debug helper for data structures."""
       print(f"\n🔍 Debugging {name}:")
       print(f"   Type: {type(data)}")
       print(f"   Length: {len(data) if hasattr(data, '__len__') else 'N/A'}")
       print(f"   Memory size: {data.__sizeof__()} bytes")
       
       if isinstance(data, dict):
           print(f"   Keys: {list(data.keys())}")
           print(f"   Sample items: {list(data.items())[:3]}")
       elif isinstance(data, (list, tuple)):
           print(f"   First 5 items: {data[:5]}")
           print(f"   Last 5 items: {data[-5:]}")
       elif isinstance(data, set):
           print(f"   Sample items: {list(data)[:5]}")
       
       print(f"   String representation: {str(data)[:100]}...")
   ```

2. **Performance Profiling:**
   ```python
   import time
   import sys
   
   def profile_operation(operation, data, description="operation"):
       """Profile a data structure operation."""
       start_memory = sys.getsizeof(data)
       start_time = time.time()
       
       result = operation(data)
       
       end_time = time.time()
       end_memory = sys.getsizeof(result) if result is not None else start_memory
       
       print(f"📊 {description}:")
       print(f"   Execution time: {end_time - start_time:.6f} seconds")
       print(f"   Memory change: {end_memory - start_memory} bytes")
       
       return result
   ```

---

**🎉 Congratulations!** You have mastered Python's core data structures and learned when and how to use each one effectively. These skills form the foundation for all advanced Python programming!

---

*Next Lab: [Lab 05 - Functions (Defining, calling, parameters, return values)](lab_05_Functions_Defining_calling_.md)*
```
```
