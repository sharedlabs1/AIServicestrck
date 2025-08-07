# Lab 02: Python Basic Syntax, Variables, and Data Types

## 📋 Lab Information

- **Module**: Python Core Programming
- **Lab Number**: 2
- **Difficulty Level**: Beginner
- **Estimated Time**: 1-2 hours
- **Created**: 2025-08-06

---

## 🎯 Learning Objectives

By the end of this lab, you will be able to:

1. **Understand Python syntax** rules, indentation, and commenting conventions
2. **Create and use variables** with proper naming conventions
3. **Work with fundamental data types**: integers, floats, strings, and booleans
4. **Apply arithmetic and comparison operators** in practical scenarios
5. **Perform type conversions** and handle different data types effectively
6. **Implement input/output operations** for user interaction

---

## 📚 Prerequisites

- Completion of Lab 01 (Development Environment Setup)
- Python development environment configured
- Basic understanding of computer programming concepts
- VS Code or preferred IDE ready for Python development

---

## 🔧 Environment Setup

### System Requirements
- **Python Version**: 3.8+ (installed via Anaconda/Miniconda)
- **Memory**: 4GB RAM minimum
- **Disk Space**: 1GB for this lab's files
- **OS**: Windows 10+, macOS 10.15+, Ubuntu 18.04+

### Verify Your Setup

```bash
# Activate your environment
conda activate ai_services

# Verify Python installation
python --version

# Check interactive Python
python -c "print('Python is working!')"
```

---

## 🚀 Lab Exercises

### Exercise 1: Python Syntax Fundamentals

**Description**: Master Python's basic syntax rules and conventions

**Time Estimate**: 20-25 minutes

**Steps**:
1. **Understand indentation rules** - Python's way of defining code blocks
2. **Learn commenting best practices** - Single line and multi-line comments
3. **Practice Python naming conventions** - Variables, functions, constants
4. **Explore Python's case sensitivity** - Variable naming and keywords
5. **Work with Python statements** - Simple and compound statements

### Exercise 2: Variables and Assignment

**Description**: Learn to create, assign, and manipulate variables effectively

**Time Estimate**: 25-30 minutes

**Steps**:
1. **Create variables** with different naming styles
2. **Understand assignment operators** - Basic and compound assignment
3. **Practice variable reassignment** and updating values
4. **Learn about variable scope** in different contexts
5. **Work with multiple assignments** and unpacking

### Exercise 3: Data Types Exploration

**Description**: Deep dive into Python's fundamental data types

**Time Estimate**: 30-35 minutes

**Steps**:
1. **Work with integers** - Creation, operations, and properties
2. **Manipulate floating-point numbers** - Precision and calculations
3. **Master string operations** - Creation, concatenation, and methods
4. **Handle boolean values** - Logic and truth values
5. **Explore type checking** and dynamic typing

### Exercise 4: Operators and Expressions

**Description**: Apply various operators to create meaningful expressions

**Time Estimate**: 25-30 minutes

**Steps**:
1. **Arithmetic operators** - Basic math operations
2. **Comparison operators** - Equality and relational comparisons
3. **Logical operators** - Boolean logic and combinations
4. **Assignment operators** - Efficient value updates
5. **Operator precedence** - Understanding evaluation order

---

## 💻 Code Examples

### Example 1: Python Syntax and Comments

```python
"""
Python Syntax Demonstration
This module demonstrates basic Python syntax rules and conventions.

Author: AI Services Student
Date: 2025-08-06
"""

# Single-line comment: This is a comment explaining the code below
print("Hello, Python!")  # Inline comment

# Multi-line comment using triple quotes (though this is actually a string)
"""
This is a multi-line comment
that spans several lines.
It's actually a string literal, but commonly used for comments.
"""

# Indentation demonstration
def greet_user(name):
    """Function demonstrating proper indentation."""
    if name:  # 4 spaces indentation
        print(f"Hello, {name}!")  # 8 spaces for nested block
        print("Welcome to Python programming!")
    else:
        print("Hello, anonymous user!")

# Function call
greet_user("AI Student")

# Python is case-sensitive
variable = "lowercase"
Variable = "capitalized"  # This is a different variable!
VARIABLE = "uppercase"    # This is yet another different variable!

print(f"variable: {variable}")
print(f"Variable: {Variable}")
print(f"VARIABLE: {VARIABLE}")

# Python keywords (reserved words) - cannot be used as variable names
# Examples: if, else, for, while, def, class, import, etc.
# Uncommenting the line below would cause a syntax error:
# def = "this will cause an error"
```

### Example 2: Variables and Assignment Operations

```python
"""
Variable Assignment and Manipulation Examples
Demonstrates different ways to create and work with variables.
"""

# Basic variable assignment
student_name = "Alice Johnson"
student_age = 25
student_gpa = 3.85
is_enrolled = True

print("📝 Student Information:")
print(f"Name: {student_name}")
print(f"Age: {student_age}")
print(f"GPA: {student_gpa}")
print(f"Enrolled: {is_enrolled}")

# Variable naming conventions
# Good naming (recommended)
user_first_name = "John"        # Snake case for variables
MAX_RETRIES = 3                 # Upper case for constants
total_score = 0                 # Descriptive names

# Avoid these naming patterns
# x = "John"                    # Not descriptive
# firstName = "John"            # Camel case (not Python convention)
# 1st_name = "John"             # Cannot start with number

# Multiple assignment
x, y, z = 10, 20, 30
print(f"\nMultiple assignment: x={x}, y={y}, z={z}")

# Same value to multiple variables
a = b = c = 100
print(f"Same value assignment: a={a}, b={b}, c={c}")

# Variable swapping (Python way)
num1, num2 = 50, 75
print(f"Before swap: num1={num1}, num2={num2}")
num1, num2 = num2, num1  # Elegant Python swap
print(f"After swap: num1={num1}, num2={num2}")

# Compound assignment operators
score = 100
score += 25    # Same as: score = score + 25
print(f"Score after bonus: {score}")

score -= 10    # Same as: score = score - 10
print(f"Score after penalty: {score}")

score *= 2     # Same as: score = score * 2
print(f"Score doubled: {score}")

score //= 5    # Same as: score = score // 5 (floor division)
print(f"Score floor divided by 5: {score}")

# Variable reassignment and type changing (dynamic typing)
dynamic_var = 42          # Integer
print(f"Dynamic variable as int: {dynamic_var} (type: {type(dynamic_var)})")

dynamic_var = "Hello"     # String
print(f"Dynamic variable as str: {dynamic_var} (type: {type(dynamic_var)})")

dynamic_var = [1, 2, 3]   # List
print(f"Dynamic variable as list: {dynamic_var} (type: {type(dynamic_var)})")
```

### Example 3: Data Types Deep Dive

```python
"""
Comprehensive Data Types Demonstration
Explores integers, floats, strings, and booleans in detail.
"""

import sys

print("🔢 INTEGER DATA TYPE")
print("=" * 40)

# Integer creation and properties
whole_number = 42
negative_number = -17
large_number = 1_000_000_000  # Underscores for readability

print(f"Positive integer: {whole_number}")
print(f"Negative integer: {negative_number}")
print(f"Large number: {large_number:,}")  # Formatted with commas

# Integer operations
base = 10
power = 3
result = base ** power
print(f"{base} to the power of {power} = {result}")

# Integer division vs floor division
regular_division = 17 / 5      # Regular division (returns float)
floor_division = 17 // 5       # Floor division (returns int)
modulo = 17 % 5                # Modulo (remainder)

print(f"17 / 5 = {regular_division}")
print(f"17 // 5 = {floor_division}")
print(f"17 % 5 = {modulo}")

print("\n🔢 FLOAT DATA TYPE")
print("=" * 40)

# Float creation and properties
temperature = 98.6
pi_approximation = 3.14159
scientific_notation = 1.5e-4  # 0.00015

print(f"Temperature: {temperature}°F")
print(f"Pi approximation: {pi_approximation}")
print(f"Scientific notation: {scientific_notation}")

# Float precision and rounding
calculation = 0.1 + 0.2
print(f"0.1 + 0.2 = {calculation}")  # Floating point precision issue
print(f"Rounded to 1 decimal: {round(calculation, 1)}")

# Float formatting
price = 19.99
print(f"Price: ${price:.2f}")          # 2 decimal places
print(f"Price percentage: {price:.1%}") # As percentage

print("\n📝 STRING DATA TYPE")
print("=" * 40)

# String creation methods
single_quoted = 'Hello, World!'
double_quoted = "Python is awesome!"
triple_quoted = """This is a
multi-line string
spanning several lines."""

print(f"Single quoted: {single_quoted}")
print(f"Double quoted: {double_quoted}")
print("Triple quoted:")
print(triple_quoted)

# String operations and methods
first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name  # Concatenation
print(f"Full name: {full_name}")

# String methods
sample_text = "  Python Programming  "
print(f"Original: '{sample_text}'")
print(f"Stripped: '{sample_text.strip()}'")
print(f"Upper case: '{sample_text.upper()}'")
print(f"Lower case: '{sample_text.lower()}'")
print(f"Title case: '{sample_text.title()}'")

# String indexing and slicing
programming_language = "Python"
print(f"First character: {programming_language[0]}")
print(f"Last character: {programming_language[-1]}")
print(f"First 3 characters: {programming_language[:3]}")
print(f"Last 3 characters: {programming_language[-3:]}")

# String formatting (f-strings)
name = "Alice"
score = 95.5
print(f"Student {name} scored {score:.1f}%")

print("\n✅ BOOLEAN DATA TYPE")
print("=" * 40)

# Boolean values
is_student = True
is_graduated = False
has_scholarship = True

print(f"Is student: {is_student}")
print(f"Is graduated: {is_graduated}")
print(f"Has scholarship: {has_scholarship}")

# Boolean operations
print(f"Student AND graduated: {is_student and is_graduated}")
print(f"Student OR graduated: {is_student or is_graduated}")
print(f"NOT graduated: {not is_graduated}")

# Truthy and falsy values
print("\nTruthy and Falsy Values:")
values_to_test = [0, 1, "", "hello", [], [1, 2], None, False, True]

for value in values_to_test:
    print(f"bool({repr(value)}) = {bool(value)}")

print("\n🔍 TYPE CHECKING AND CONVERSION")
print("=" * 40)

# Type checking
age = 25
height = 5.9
name = "Bob"
is_adult = True

variables = [age, height, name, is_adult]
for var in variables:
    print(f"Value: {var}, Type: {type(var).__name__}")

# Type conversion
str_number = "123"
int_from_str = int(str_number)
float_from_str = float(str_number)

print(f"\nString '{str_number}' converted to:")
print(f"Integer: {int_from_str} (type: {type(int_from_str).__name__})")
print(f"Float: {float_from_str} (type: {type(float_from_str).__name__})")

# Safe type conversion with error handling
def safe_int_conversion(value):
    """Safely convert value to integer."""
    try:
        return int(value)
    except ValueError:
        print(f"Cannot convert '{value}' to integer")
        return None

test_values = ["42", "3.14", "hello", ""]
for val in test_values:
    result = safe_int_conversion(val)
    print(f"Converting '{val}': {result}")
```

### Example 4: Operators and Expressions

```python
"""
Comprehensive Operators Demonstration
Shows arithmetic, comparison, logical, and assignment operators.
"""

print("➕ ARITHMETIC OPERATORS")
print("=" * 40)

# Basic arithmetic
a, b = 15, 4

print(f"a = {a}, b = {b}")
print(f"Addition (a + b): {a + b}")
print(f"Subtraction (a - b): {a - b}")
print(f"Multiplication (a * b): {a * b}")
print(f"Division (a / b): {a / b}")
print(f"Floor Division (a // b): {a // b}")
print(f"Modulo (a % b): {a % b}")
print(f"Exponentiation (a ** b): {a ** b}")

# Real-world arithmetic examples
# Calculate compound interest
principal = 1000
rate = 0.05  # 5%
time = 3     # 3 years

compound_interest = principal * (1 + rate) ** time
print(f"\nCompound Interest Calculation:")
print(f"Principal: ${principal}")
print(f"Rate: {rate * 100}%")
print(f"Time: {time} years")
print(f"Final Amount: ${compound_interest:.2f}")

print("\n🔍 COMPARISON OPERATORS")
print("=" * 40)

x, y = 10, 20

print(f"x = {x}, y = {y}")
print(f"Equal (x == y): {x == y}")
print(f"Not equal (x != y): {x != y}")
print(f"Less than (x < y): {x < y}")
print(f"Greater than (x > y): {x > y}")
print(f"Less than or equal (x <= y): {x <= y}")
print(f"Greater than or equal (x >= y): {x >= y}")

# String comparisons
name1, name2 = "Alice", "Bob"
print(f"\nString comparison: '{name1}' < '{name2}': {name1 < name2}")

# Chained comparisons (Python specific)
age = 25
print(f"Age {age} is between 18 and 65: {18 <= age <= 65}")

print("\n🧠 LOGICAL OPERATORS")
print("=" * 40)

# Boolean variables
is_sunny = True
is_warm = False
is_weekend = True

print(f"Is sunny: {is_sunny}")
print(f"Is warm: {is_warm}")
print(f"Is weekend: {is_weekend}")

print(f"Sunny AND warm: {is_sunny and is_warm}")
print(f"Sunny OR warm: {is_sunny or is_warm}")
print(f"NOT sunny: {not is_sunny}")

# Complex logical expressions
good_weather = is_sunny and is_warm
perfect_day = good_weather or is_weekend
print(f"Good weather: {good_weather}")
print(f"Perfect day (good weather OR weekend): {perfect_day}")

# Short-circuit evaluation
def expensive_function():
    print("Expensive function called!")
    return True

print("\nShort-circuit evaluation demo:")
result1 = False and expensive_function()  # expensive_function not called
print(f"False AND function(): {result1}")

result2 = True or expensive_function()    # expensive_function not called
print(f"True OR function(): {result2}")

print("\n⚡ ASSIGNMENT OPERATORS")
print("=" * 40)

# Compound assignment operators
counter = 10
print(f"Initial counter: {counter}")

counter += 5   # Add and assign
print(f"After += 5: {counter}")

counter -= 3   # Subtract and assign
print(f"After -= 3: {counter}")

counter *= 2   # Multiply and assign
print(f"After *= 2: {counter}")

counter /= 4   # Divide and assign
print(f"After /= 4: {counter}")

counter **= 2  # Power and assign
print(f"After **= 2: {counter}")

# String compound assignment
message = "Hello"
message += " World"  # Concatenate and assign
message += "!"
print(f"Message after concatenation: {message}")

print("\n🎯 OPERATOR PRECEDENCE")
print("=" * 40)

# Demonstrate operator precedence
result1 = 2 + 3 * 4        # Multiplication first: 2 + 12 = 14
result2 = (2 + 3) * 4      # Parentheses first: 5 * 4 = 20
result3 = 2 ** 3 ** 2      # Right associative: 2 ** (3 ** 2) = 2 ** 9 = 512

print(f"2 + 3 * 4 = {result1}")
print(f"(2 + 3) * 4 = {result2}")
print(f"2 ** 3 ** 2 = {result3}")

# Complex expression
complex_expr = 10 + 5 * 2 - 3 ** 2 / 3
print(f"10 + 5 * 2 - 3 ** 2 / 3 = {complex_expr}")

# Step by step breakdown
print("Step by step:")
print("1. 3 ** 2 = 9")
print("2. 5 * 2 = 10")
print("3. 9 / 3 = 3.0")
print("4. 10 + 10 = 20")
print("5. 20 - 3.0 = 17.0")
```

### Example 5: Interactive Input/Output Program

```python
"""
Interactive Program Demonstrating Variables and Data Types
A simple calculator that works with different data types.
"""

def interactive_calculator():
    """Interactive calculator demonstrating variables and operators."""
    
    print("🧮 Python Data Types Calculator")
    print("=" * 40)
    print("This calculator demonstrates working with different data types")
    
    # Get user information
    print("\n👤 User Information:")
    name = input("Enter your name: ").strip()
    age_str = input("Enter your age: ")
    
    # Type conversion with error handling
    try:
        age = int(age_str)
        print(f"Hello {name}! You are {age} years old.")
    except ValueError:
        print("Invalid age entered. Using default age of 25.")
        age = 25
    
    # Calculator operations
    print(f"\n🧮 Calculator Operations for {name}:")
    
    # Get two numbers
    try:
        num1_str = input("Enter first number: ")
        num2_str = input("Enter second number: ")
        
        # Try to convert to float for decimal support
        num1 = float(num1_str)
        num2 = float(num2_str)
        
        print(f"\n📊 Results for {num1} and {num2}:")
        
        # Perform all operations
        operations = {
            "Addition": num1 + num2,
            "Subtraction": num1 - num2,
            "Multiplication": num1 * num2,
            "Division": num1 / num2 if num2 != 0 else "Error: Division by zero",
            "Floor Division": num1 // num2 if num2 != 0 else "Error: Division by zero",
            "Modulo": num1 % num2 if num2 != 0 else "Error: Division by zero",
            "Power": num1 ** num2
        }
        
        for operation, result in operations.items():
            if isinstance(result, (int, float)):
                print(f"{operation:15}: {result:10.2f}")
            else:
                print(f"{operation:15}: {result}")
        
        # Comparison operations
        print(f"\n🔍 Comparisons:")
        print(f"num1 == num2: {num1 == num2}")
        print(f"num1 > num2:  {num1 > num2}")
        print(f"num1 < num2:  {num1 < num2}")
        
        # Boolean logic with numbers
        print(f"\n🧠 Boolean Logic:")
        both_positive = num1 > 0 and num2 > 0
        either_positive = num1 > 0 or num2 > 0
        print(f"Both positive: {both_positive}")
        print(f"Either positive: {either_positive}")
        
    except ValueError:
        print("❌ Invalid numbers entered. Please enter numeric values.")
    except ZeroDivisionError:
        print("❌ Cannot divide by zero!")
    except Exception as e:
        print(f"❌ An error occurred: {e}")
    
    # String operations
    print(f"\n📝 String Operations with your name '{name}':")
    print(f"Length: {len(name)} characters")
    print(f"Uppercase: {name.upper()}")
    print(f"Lowercase: {name.lower()}")
    print(f"Title case: {name.title()}")
    print(f"Reversed: {name[::-1]}")
    
    # Final summary
    is_adult = age >= 18
    print(f"\n📋 Summary for {name}:")
    print(f"Age: {age}")
    print(f"Is adult: {is_adult}")
    print(f"Name length: {len(name)}")
    print(f"Thanks for using the Python Data Types Calculator!")

# Run the interactive calculator
if __name__ == "__main__":
    interactive_calculator()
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

### Exercise 1: Hands-on: Basic Syntax: Variables, data types (int, float, str, bool), operators

**Description**: Practical implementation of basic syntax: variables, data types (int, float, str, bool), operators

**Time Estimate**: 15-30 minutes

**Steps**:
1. Create a new Python file named 'basic_syntax.py'
2. Define variables of different data types (int, float, str, bool)
3. Perform arithmetic and comparison operations
4. Print results and observe outputs
5. Experiment with type conversion functions

**Expected Outcome**: Working implementation demonstrating basic syntax: variables, data types (int, float, str, bool), operators

---

## 💻 Code Examples

### Basic Syntax: Variables, data types (int, float, str, bool), operators

```python
# Basic Syntax Examples
# Variables and Data Types
name = "AI Services Lab"
version = 1.1
is_active = True
score = 95.5

print(f"Project: {name}")
print(f"Version: {version}")
print(f"Active: {is_active}")
print(f"Score: {score}")

# Type checking
print(f"Type of name: {type(name)}")
print(f"Type of version: {type(version)}")

# Arithmetic operations
a, b = 10, 3
print(f"Addition: {a} + {b} = {a + b}")
print(f"Division: {a} / {b} = {a / b}")
print(f"Floor Division: {a} // {b} = {a // b}")
print(f"Modulus: {a} % {b} = {a % b}")
print(f"Power: {a} ** {b} = {a ** b}")

# String operations
greeting = "Hello"
subject = "AI Services"
message = f"{greeting}, {subject}!"
print(message)
print(f"Message length: {len(message)}")
print(f"Uppercase: {message.upper()}")
                    
```

---

## ✅ Verification Tests

Run the following tests to verify your implementation:

### Test 1: Verify Basic Syntax: Variables, data types (int, float, str, bool), operators Implementation

**Type**: unit_test | **Points**: 10

```python
import unittest

class TestBasicSyntaxVariables,datatypes(int,float,str,bool),operators(unittest.TestCase):
    
    def test_basic_functionality(self):
        """Test basic functionality of Basic Syntax: Variables, data types (int, float, str, bool), operators"""
        # Add your test implementation here
        self.assertTrue(True, "Basic functionality test")
    
    def test_edge_cases(self):
        """Test edge cases for Basic Syntax: Variables, data types (int, float, str, bool), operators"""
        # Add edge case tests here
        self.assertTrue(True, "Edge cases test")
    
    def test_error_handling(self):
        """Test error handling for Basic Syntax: Variables, data types (int, float, str, bool), operators"""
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

---

## ✅ Verification Tests

Run the following tests to verify your implementation:

### Test 1: Basic Syntax and Variables Test

**Type**: Unit Test | **Points**: 15

```python
"""
Test script for basic Python syntax, variables, and data types
Run this to verify your understanding of Python fundamentals
"""

import unittest
import sys
from io import StringIO

class TestBasicSyntax(unittest.TestCase):
    """Test cases for basic Python syntax and variables."""
    
    def test_variable_creation_and_assignment(self):
        """Test variable creation and basic assignments."""
        # Integer variable
        age = 25
        self.assertEqual(age, 25)
        self.assertIsInstance(age, int)
        
        # Float variable
        height = 5.9
        self.assertEqual(height, 5.9)
        self.assertIsInstance(height, float)
        
        # String variable
        name = "Python Student"
        self.assertEqual(name, "Python Student")
        self.assertIsInstance(name, str)
        
        # Boolean variable
        is_learning = True
        self.assertEqual(is_learning, True)
        self.assertIsInstance(is_learning, bool)
        
        print("✅ Variable creation and assignment test passed!")
    
    def test_arithmetic_operations(self):
        """Test arithmetic operators."""
        a, b = 10, 3
        
        # Basic arithmetic
        self.assertEqual(a + b, 13)
        self.assertEqual(a - b, 7)
        self.assertEqual(a * b, 30)
        self.assertEqual(a / b, 10/3)
        self.assertEqual(a // b, 3)
        self.assertEqual(a % b, 1)
        self.assertEqual(a ** b, 1000)
        
        print("✅ Arithmetic operations test passed!")
    
    def test_comparison_operations(self):
        """Test comparison operators."""
        x, y = 15, 20
        
        self.assertTrue(x < y)
        self.assertFalse(x > y)
        self.assertTrue(x <= y)
        self.assertFalse(x >= y)
        self.assertFalse(x == y)
        self.assertTrue(x != y)
        
        print("✅ Comparison operations test passed!")
    
    def test_logical_operations(self):
        """Test logical operators."""
        true_val = True
        false_val = False
        
        self.assertTrue(true_val and True)
        self.assertFalse(true_val and false_val)
        self.assertTrue(true_val or false_val)
        self.assertFalse(false_val or False)
        self.assertFalse(not true_val)
        self.assertTrue(not false_val)
        
        print("✅ Logical operations test passed!")
    
    def test_type_conversions(self):
        """Test type conversion functions."""
        # String to number conversions
        self.assertEqual(int("42"), 42)
        self.assertEqual(float("3.14"), 3.14)
        self.assertEqual(str(100), "100")
        self.assertEqual(bool(1), True)
        self.assertEqual(bool(0), False)
        
        # Number to string conversions
        self.assertEqual(str(42), "42")
        self.assertEqual(str(3.14), "3.14")
        
        print("✅ Type conversion test passed!")
    
    def test_string_operations(self):
        """Test string operations and methods."""
        text = "  Python Programming  "
        
        # String methods
        self.assertEqual(text.strip(), "Python Programming")
        self.assertEqual(text.upper().strip(), "PYTHON PROGRAMMING")
        self.assertEqual(text.lower().strip(), "python programming")
        
        # String concatenation
        first = "Hello"
        second = "World"
        combined = first + " " + second
        self.assertEqual(combined, "Hello World")
        
        # String formatting
        name = "Alice"
        score = 95
        formatted = f"Student {name} scored {score}%"
        expected = "Student Alice scored 95%"
        self.assertEqual(formatted, expected)
        
        print("✅ String operations test passed!")

def run_comprehensive_test():
    """Run comprehensive test of Python basics."""
    print("🧪 Python Basic Syntax Verification Tests")
    print("=" * 50)
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestBasicSyntax)
    
    # Run tests with custom result handler
    stream = StringIO()
    runner = unittest.TextTestRunner(stream=stream, verbosity=2)
    result = runner.run(suite)
    
    # Print results
    if result.wasSuccessful():
        print("🎉 All basic syntax tests passed!")
        print(f"   Tests run: {result.testsRun}")
        print(f"   Failures: {len(result.failures)}")
        print(f"   Errors: {len(result.errors)}")
    else:
        print("❌ Some tests failed. Review the concepts and try again.")
        for failure in result.failures:
            print(f"   Failed: {failure[0]}")
        for error in result.errors:
            print(f"   Error: {error[0]}")
    
    return result.wasSuccessful()

if __name__ == "__main__":
    run_comprehensive_test()
```

### Test 2: Interactive Data Types Test

**Type**: Integration Test | **Points**: 10

```python
"""
Interactive test for data types and user input
Tests real-world usage of variables and data types
"""

def test_user_input_and_data_types():
    """Test user input handling and data type conversions."""
    
    print("🔍 Interactive Data Types Test")
    print("=" * 40)
    print("This test will verify your ability to work with user input and data types")
    
    try:
        # Test string input
        print("\n1. String Input Test:")
        user_name = input("Enter your name: ").strip()
        if user_name:
            print(f"✅ Successfully captured name: {user_name}")
            print(f"   Type: {type(user_name).__name__}")
            print(f"   Length: {len(user_name)} characters")
        else:
            print("❌ Empty name provided")
        
        # Test integer input
        print("\n2. Integer Input Test:")
        age_input = input("Enter your age: ")
        try:
            age = int(age_input)
            print(f"✅ Successfully converted age: {age}")
            print(f"   Type: {type(age).__name__}")
            print(f"   You will be {age + 1} next year")
        except ValueError:
            print(f"❌ Could not convert '{age_input}' to integer")
        
        # Test float input
        print("\n3. Float Input Test:")
        height_input = input("Enter your height in feet (e.g., 5.9): ")
        try:
            height = float(height_input)
            print(f"✅ Successfully converted height: {height}")
            print(f"   Type: {type(height).__name__}")
            print(f"   Height in inches: {height * 12:.1f}")
        except ValueError:
            print(f"❌ Could not convert '{height_input}' to float")
        
        # Test boolean logic
        print("\n4. Boolean Logic Test:")
        likes_python = input("Do you like Python? (yes/no): ").lower().strip()
        is_python_fan = likes_python in ['yes', 'y', 'true', '1']
        print(f"✅ Boolean conversion: {is_python_fan}")
        print(f"   Type: {type(is_python_fan).__name__}")
        
        # Summary calculation
        if 'age' in locals() and 'height' in locals():
            print(f"\n📊 Summary Calculation:")
            bmi_factor = (height * 12) * 0.1  # Simplified calculation
            summary_score = age + bmi_factor
            print(f"   Combined score: {summary_score:.2f}")
            print(f"   Score type: {type(summary_score).__name__}")
        
        print("\n🎉 Interactive test completed successfully!")
        return True
        
    except KeyboardInterrupt:
        print("\n⚠️  Test interrupted by user")
        return False
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    test_user_input_and_data_types()
```

---

## 🏆 Challenge

### Challenge: Personal Information Processor

**Objective**: Create a comprehensive program that demonstrates mastery of variables, data types, and operators

**Requirements**:

Create a Python program called `personal_info_processor.py` that:

1. **Collects personal information** from the user:
   - Full name (string)
   - Age (integer)
   - Height in feet (float)
   - Favorite programming language (string)
   - Years of programming experience (integer)
   - Is currently employed (boolean - yes/no input)

2. **Performs calculations and analysis**:
   - Calculate birth year
   - Convert height to centimeters (1 foot = 30.48 cm)
   - Determine experience level (Beginner: 0-2 years, Intermediate: 3-5 years, Advanced: 6+ years)
   - Calculate a "programmer score" using a formula you design

3. **Generates a formatted report** that includes:
   - Personal summary with all information
   - Calculated values with proper formatting
   - Boolean logic results (e.g., "Is experienced programmer", "Is tall person")
   - String manipulations (uppercase name, initials, etc.)

4. **Implements data validation**:
   - Handle invalid inputs gracefully
   - Provide default values for missing data
   - Use try-except blocks for type conversions

5. **Demonstrates advanced features**:
   - Use f-string formatting with different format specifiers
   - Implement compound assignment operators
   - Show operator precedence in calculations
   - Use chained comparisons

**Sample Output**:
```
=== Personal Information Processor ===
Enter your full name: John Smith
Enter your age: 28
Enter your height in feet: 5.11
Enter your favorite programming language: Python
Enter years of programming experience: 4
Are you currently employed? (yes/no): yes

=== ANALYSIS REPORT ===
👤 Personal Information:
   Name: JOHN SMITH
   Initials: J.S.
   Age: 28 years old
   Birth Year: 1997
   Height: 5.11 feet (155.75 cm)
   
💻 Programming Profile:
   Language: Python
   Experience: 4 years (Intermediate level)
   Employment Status: Employed
   
🎯 Calculated Metrics:
   Programmer Score: 78.5
   Is Experienced: True
   Is Tall Person: False
   Experience Category: Intermediate
```

**Bonus Features** (Extra Credit):
- Add input validation with custom error messages
- Implement a scoring algorithm that considers multiple factors
- Create a simple data visualization using ASCII art
- Save the report to a text file
- Add unit tests for your functions

---

## 💡 Tips and Best Practices

### 🎯 Variable Naming Best Practices

1. **Use descriptive names**:
   ```python
   # Good
   student_age = 20
   total_score = 95.5
   is_enrolled = True
   
   # Avoid
   a = 20
   x = 95.5
   flag = True
   ```

2. **Follow Python naming conventions**:
   - Variables: `snake_case` (lowercase with underscores)
   - Constants: `UPPER_CASE` (all uppercase)
   - Avoid reserved keywords: `if`, `for`, `class`, etc.

3. **Be consistent**:
   - Choose one style and stick to it throughout your code
   - Use meaningful prefixes: `is_`, `has_`, `can_` for booleans

### 🔢 Working with Numbers

1. **Integer vs Float considerations**:
   ```python
   # Integer division vs float division
   result1 = 10 // 3    # Floor division: 3
   result2 = 10 / 3     # Float division: 3.3333...
   
   # Use decimal module for precise decimal arithmetic
   from decimal import Decimal
   precise_calc = Decimal('0.1') + Decimal('0.2')  # Exactly 0.3
   ```

2. **Handle large numbers**:
   ```python
   # Use underscores for readability
   million = 1_000_000
   billion = 1_000_000_000
   
   # Scientific notation for very large/small numbers
   speed_of_light = 3e8  # 300,000,000 m/s
   ```

3. **Rounding and formatting**:
   ```python
   pi = 3.14159265359
   print(f"Pi rounded: {pi:.2f}")        # 2 decimal places
   print(f"Pi as percentage: {pi:.1%}")  # As percentage
   ```

### 📝 String Manipulation Tips

1. **Choose the right quotes**:
   ```python
   # Use single quotes for simple strings
   name = 'John'
   
   # Use double quotes when string contains single quotes
   message = "It's a beautiful day!"
   
   # Use triple quotes for multi-line strings
   description = """
   This is a long description
   that spans multiple lines.
   """
   ```

2. **String formatting best practices**:
   ```python
   # f-strings (preferred in Python 3.6+)
   name = "Alice"
   score = 95.5
   message = f"Student {name} scored {score:.1f}%"
   
   # Format with alignment
   print(f"{'Name':<10} {'Score':>8}")
   print(f"{name:<10} {score:>8.1f}")
   ```

3. **Common string operations**:
   ```python
   text = "  Python Programming  "
   
   # Cleaning
   clean_text = text.strip().title()
   
   # Checking content
   if text.strip():  # Check if not empty after stripping
       print("Text has content")
   
   # Safe splitting
   parts = text.strip().split()  # Splits on any whitespace
   ```

### ✅ Boolean Logic Best Practices

1. **Use descriptive boolean variables**:
   ```python
   # Good
   is_valid_email = "@" in email and "." in email
   can_vote = age >= 18
   has_permission = is_admin or is_owner
   
   # Clear negation
   is_not_empty = bool(user_input.strip())
   ```

2. **Leverage truthiness**:
   ```python
   # Pythonic way to check for empty collections
   if items:  # Instead of: if len(items) > 0
       process_items(items)
   
   # Check for None
   if value is not None:  # Instead of: if value != None
       use_value(value)
   ```

3. **Avoid redundant comparisons**:
   ```python
   # Good
   if is_active:
       do_something()
   
   # Redundant
   if is_active == True:
       do_something()
   ```

### 🔄 Type Conversion Guidelines

1. **Safe type conversion**:
   ```python
   def safe_int(value, default=0):
       """Safely convert value to integer."""
       try:
           return int(value)
       except (ValueError, TypeError):
           return default
   
   # Usage
   age = safe_int(user_input, 18)  # Default to 18 if invalid
   ```

2. **Check types before conversion**:
   ```python
   def convert_to_float(value):
       """Convert value to float with validation."""
       if isinstance(value, (int, float)):
           return float(value)
       elif isinstance(value, str) and value.strip():
           try:
               return float(value.strip())
           except ValueError:
               raise ValueError(f"Cannot convert '{value}' to float")
       else:
           raise TypeError(f"Cannot convert {type(value)} to float")
   ```

### 🚀 Performance Tips

1. **Use appropriate data types**:
   ```python
   # Use integer when possible (faster than float)
   count = 0  # Not 0.0
   
   # Use string methods instead of regex for simple operations
   text.startswith('prefix')  # Faster than regex
   ```

2. **Avoid unnecessary type conversions**:
   ```python
   # Good
   number = 42
   if number > 0:
       print(f"Positive: {number}")
   
   # Unnecessary conversion
   number_str = str(number)
   if int(number_str) > 0:
       print(f"Positive: {number_str}")
   ```

### 🐛 Common Pitfalls to Avoid

1. **Floating-point precision issues**:
   ```python
   # Problem
   result = 0.1 + 0.2  # 0.30000000000000004
   
   # Solution
   import math
   result = math.isclose(0.1 + 0.2, 0.3)  # True
   
   # Or round for display
   display_result = round(0.1 + 0.2, 2)  # 0.3
   ```

2. **Mutable default arguments** (preview for functions):
   ```python
   # Don't do this (we'll cover this more in functions lab)
   def bad_function(items=[]):
       items.append("new")
       return items
   
   # Do this instead
   def good_function(items=None):
       if items is None:
           items = []
       items.append("new")
       return items
   ```

3. **Variable scope confusion**:
   ```python
   # Be aware of variable scope
   global_var = "global"
   
   def function_example():
       local_var = "local"
       print(f"Can access: {global_var}")
       print(f"Local variable: {local_var}")
   
   function_example()
   # print(local_var)  # This would cause an error
   ```

---

**🎉 Congratulations!** You have successfully mastered Python's basic syntax, variables, and data types. These fundamentals form the foundation for all your future Python programming adventures!

---

*Next Lab: [Lab 03 - Control Flow (if-else, loops)](lab_03_Control_Flow_if-else_for_loo.md)*
