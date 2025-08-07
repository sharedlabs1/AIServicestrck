# Lab 03: Control Flow - Conditional Statements and Loops

## 📋 Lab Information

- **Module**: Python Core Programming
- **Lab Number**: 3
- **Difficulty Level**: Beginner
- **Estimated Time**: 1-2 hours
- **Created**: 2025-08-06

---

## 🎯 Learning Objectives

By the end of this lab, you will be able to:

1. **Master conditional statements** using if, elif, and else clauses
2. **Implement for loops** for iteration over sequences and ranges
3. **Create while loops** for condition-based repetition
4. **Apply loop control statements** including break, continue, and pass
5. **Design nested control structures** for complex logic
6. **Handle edge cases** and implement robust conditional logic

---

## 📚 Prerequisites

- Completion of Lab 01 (Development Environment Setup)
- Completion of Lab 02 (Basic Syntax and Variables)
- Understanding of boolean expressions and comparison operators
- Knowledge of data types and basic operators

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

# Test basic control flow
python -c "
for i in range(3):
    if i % 2 == 0:
        print(f'Even: {i}')
    else:
        print(f'Odd: {i}')
"
```

---

## 🚀 Lab Exercises

### Exercise 1: Conditional Statements (if-elif-else)

**Description**: Master decision-making with conditional statements

**Time Estimate**: 25-30 minutes

**Steps**:
1. **Simple if statements** - Basic condition checking
2. **if-else structures** - Binary decision making
3. **if-elif-else chains** - Multiple condition handling
4. **Nested conditionals** - Complex decision trees
5. **Conditional expressions** - Ternary operators in Python

### Exercise 2: For Loops and Iteration

**Description**: Learn to iterate over sequences and collections

**Time Estimate**: 30-35 minutes

**Steps**:
1. **Basic for loops** - Iterating over ranges and sequences
2. **Loop with different data types** - Strings, lists, and dictionaries
3. **Enumerate and zip functions** - Advanced iteration techniques
4. **Loop control** - Using break and continue
5. **Nested for loops** - Multi-dimensional iteration

### Exercise 3: While Loops and Condition-Based Iteration

**Description**: Implement loops that run based on conditions

**Time Estimate**: 25-30 minutes

**Steps**:
1. **Basic while loops** - Condition-based repetition
2. **Input validation loops** - User input handling
3. **Infinite loops and safeguards** - Preventing endless execution
4. **While-else constructs** - Alternative execution paths
5. **Loop optimization** - Efficient condition checking

### Exercise 4: Advanced Control Flow Patterns

**Description**: Combine different control structures for complex logic

**Time Estimate**: 20-25 minutes

**Steps**:
1. **Nested control structures** - Loops within conditionals
2. **Loop patterns** - Common iteration scenarios
3. **Early exits and guards** - Efficient control flow
4. **Exception handling preview** - Basic error control
5. **Code organization** - Writing readable control flow

---

## 💻 Code Examples

### Example 1: Conditional Statements Deep Dive

```python
"""
Comprehensive Conditional Statements Examples
Demonstrates all forms of if-elif-else structures
"""

print("🔀 CONDITIONAL STATEMENTS EXAMPLES")
print("=" * 50)

# Example 1: Simple if statement
temperature = 75
if temperature > 70:
    print(f"It's warm outside! Temperature: {temperature}°F")

print()

# Example 2: if-else statement
age = 20
if age >= 18:
    print(f"Age {age}: You are an adult and can vote!")
else:
    print(f"Age {age}: You are a minor and cannot vote yet.")

print()

# Example 3: if-elif-else chain
score = 85

if score >= 90:
    grade = "A"
    message = "Excellent work!"
elif score >= 80:
    grade = "B"
    message = "Good job!"
elif score >= 70:
    grade = "C"
    message = "Satisfactory"
elif score >= 60:
    grade = "D"
    message = "Needs improvement"
else:
    grade = "F"
    message = "Please see instructor"

print(f"Score: {score}")
print(f"Grade: {grade}")
print(f"Comment: {message}")

print()

# Example 4: Nested conditionals
username = "admin"
password = "secret123"
is_active = True

print("🔐 Login System Example:")
if username == "admin":
    if password == "secret123":
        if is_active:
            print("✅ Login successful! Welcome, administrator.")
            access_level = "full"
        else:
            print("❌ Account is deactivated. Contact support.")
            access_level = "none"
    else:
        print("❌ Incorrect password.")
        access_level = "none"
else:
    print("❌ User not found.")
    access_level = "none"

print(f"Access level: {access_level}")

print()

# Example 5: Complex conditions with logical operators
user_age = 25
has_license = True
has_insurance = True
has_violations = False

print("🚗 Driver Eligibility Check:")
if (user_age >= 18 and has_license and has_insurance and not has_violations):
    eligibility = "Eligible to drive"
    print(f"✅ {eligibility}")
elif user_age < 18:
    eligibility = "Too young to drive"
    print(f"❌ {eligibility}")
elif not has_license:
    eligibility = "No valid license"
    print(f"❌ {eligibility}")
elif not has_insurance:
    eligibility = "No insurance coverage"
    print(f"❌ {eligibility}")
elif has_violations:
    eligibility = "Has traffic violations"
    print(f"❌ {eligibility}")
else:
    eligibility = "Unknown issue"
    print(f"❓ {eligibility}")

print()

# Example 6: Ternary operator (conditional expression)
weather = "sunny"
activity = "go to the beach" if weather == "sunny" else "stay indoors"
print(f"Weather is {weather}, so let's {activity}")

# Multiple ternary operators
number = 15
description = "positive" if number > 0 else "negative" if number < 0 else "zero"
print(f"Number {number} is {description}")

print()

# Example 7: Checking multiple conditions efficiently
def check_number_properties(num):
    """Analyze properties of a number."""
    print(f"🔢 Analyzing number: {num}")
    
    # Multiple independent checks
    if num > 0:
        print("  ✅ Positive")
    elif num < 0:
        print("  ❌ Negative")
    else:
        print("  ⚪ Zero")
    
    if num % 2 == 0:
        print("  ✅ Even")
    else:
        print("  ❌ Odd")
    
    if num % 3 == 0:
        print("  ✅ Divisible by 3")
    
    if num > 100:
        print("  ✅ Large number (>100)")
    
    # Complex condition
    if 10 <= num <= 20:
        print("  ✅ In range 10-20")

# Test the function
test_numbers = [15, -7, 0, 102]
for test_num in test_numbers:
    check_number_properties(test_num)
    print()
```

### Example 2: For Loops Mastery

```python
"""
Comprehensive For Loops Examples
Demonstrates various iteration patterns and techniques
"""

print("🔄 FOR LOOPS EXAMPLES")
print("=" * 50)

# Example 1: Basic range loops
print("1. Basic Range Loops:")
print("Counting 1 to 5:")
for i in range(1, 6):
    print(f"  Count: {i}")

print("\nCounting by 2s from 0 to 10:")
for i in range(0, 11, 2):
    print(f"  Even: {i}")

print("\nCountdown from 10 to 1:")
for i in range(10, 0, -1):
    print(f"  Countdown: {i}")

print()

# Example 2: Iterating over strings
print("2. String Iteration:")
message = "Python"
print(f"Letters in '{message}':")
for letter in message:
    print(f"  Letter: {letter}")

print("\nString with positions:")
for position, letter in enumerate(message):
    print(f"  Position {position}: {letter}")

print()

# Example 3: Iterating over lists
print("3. List Iteration:")
fruits = ["apple", "banana", "orange", "grape"]
print("Fruits in our list:")
for fruit in fruits:
    print(f"  🍎 {fruit.title()}")

print("\nFruits with index:")
for index, fruit in enumerate(fruits):
    print(f"  {index + 1}. {fruit.title()}")

print()

# Example 4: Iterating over dictionaries
print("4. Dictionary Iteration:")
student_grades = {
    "Alice": 95,
    "Bob": 87,
    "Charlie": 92,
    "Diana": 88
}

print("Student grades:")
for name, grade in student_grades.items():
    print(f"  {name}: {grade}%")

print("\nJust the names:")
for name in student_grades.keys():
    print(f"  Student: {name}")

print("\nJust the grades:")
for grade in student_grades.values():
    print(f"  Grade: {grade}%")

print()

# Example 5: Nested loops
print("5. Nested Loops:")
print("Multiplication table (1-5):")
for i in range(1, 6):
    for j in range(1, 6):
        result = i * j
        print(f"{result:3}", end=" ")
    print()  # New line after each row

print()

# Example 6: Loop with conditions
print("6. Loops with Conditions:")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("Processing numbers 1-10:")

even_count = 0
odd_count = 0

for num in numbers:
    if num % 2 == 0:
        print(f"  {num} is even")
        even_count += 1
    else:
        print(f"  {num} is odd")
        odd_count += 1

print(f"\nSummary: {even_count} even, {odd_count} odd numbers")

print()

# Example 7: Using zip to iterate multiple sequences
print("7. Zip Function:")
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
cities = ["New York", "Los Angeles", "Chicago"]

print("Combined information:")
for name, age, city in zip(names, ages, cities):
    print(f"  {name} is {age} years old and lives in {city}")

print()

# Example 8: Loop control with break and continue
print("8. Loop Control:")
print("Finding first number divisible by 7:")
for num in range(1, 100):
    if num % 7 == 0:
        print(f"  Found: {num}")
        break  # Exit loop immediately
else:
    print("  No number found")  # This runs if loop completes without break

print("\nSkipping multiples of 3:")
for num in range(1, 11):
    if num % 3 == 0:
        continue  # Skip rest of loop iteration
    print(f"  Processing: {num}")

print()

# Example 9: List comprehension (advanced for loop)
print("9. List Comprehension Preview:")
squares = [x**2 for x in range(1, 6)]
print(f"Squares of 1-5: {squares}")

even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
print(f"Even squares: {even_squares}")
```

### Example 3: While Loops and Advanced Patterns

```python
"""
Comprehensive While Loops Examples
Demonstrates condition-based iteration and patterns
"""

import random
import time

print("🔂 WHILE LOOPS EXAMPLES")
print("=" * 50)

# Example 1: Basic while loop
print("1. Basic While Loop:")
count = 1
while count <= 5:
    print(f"  Count: {count}")
    count += 1
print("  Loop completed!")

print()

# Example 2: User input validation
print("2. Input Validation:")
def get_valid_age():
    """Get valid age input from user."""
    while True:
        try:
            age_input = input("Enter your age (18-120): ")
            age = int(age_input)
            
            if 18 <= age <= 120:
                return age
            else:
                print("  ❌ Age must be between 18 and 120")
        except ValueError:
            print("  ❌ Please enter a valid number")

# Uncomment to test interactively
# user_age = get_valid_age()
# print(f"  ✅ Valid age entered: {user_age}")

print()

# Example 3: Countdown timer
print("3. Countdown Timer:")
def countdown(start_time):
    """Simple countdown timer."""
    while start_time > 0:
        print(f"  Time remaining: {start_time} seconds")
        time.sleep(1)  # Wait 1 second
        start_time -= 1
    print("  🎉 Time's up!")

# Uncomment to see actual countdown (takes 5 seconds)
# countdown(5)

# Simulate countdown without delay
start = 5
while start > 0:
    print(f"  Simulated countdown: {start}")
    start -= 1
print("  🎉 Countdown complete!")

print()

# Example 4: While loop with else
print("4. While-Else Pattern:")
number = 15
divisor = 2

print(f"Finding divisor for {number}:")
while divisor < number:
    if number % divisor == 0:
        print(f"  Found divisor: {divisor}")
        break
    divisor += 1
else:
    print(f"  {number} is prime (no divisors found)")

print()

# Example 5: Accumulator pattern
print("5. Accumulator Pattern:")
print("Summing numbers until total exceeds 100:")
total = 0
current_number = 1

while total <= 100:
    total += current_number
    print(f"  Added {current_number}, total: {total}")
    current_number += 1

print(f"  Final total: {total}")

print()

# Example 6: Sentinel-controlled loop
print("6. Sentinel-Controlled Loop:")
print("Enter numbers to sum (0 to stop):")

# Simulate user input for demonstration
simulated_inputs = [5, 10, 15, 8, 0]
input_index = 0

total_sum = 0
while True:
    # Simulate getting input
    if input_index < len(simulated_inputs):
        number = simulated_inputs[input_index]
        print(f"  Input: {number}")
        input_index += 1
    else:
        number = 0
    
    if number == 0:
        break
    total_sum += number
    print(f"  Running sum: {total_sum}")

print(f"  Final sum: {total_sum}")

print()

# Example 7: Guessing game logic
print("7. Number Guessing Game Logic:")
secret_number = random.randint(1, 10)
max_attempts = 3
attempts = 0

print(f"Guess the number between 1 and 10 (you have {max_attempts} attempts)")

# Simulate guesses for demonstration
simulated_guesses = [5, 8, secret_number]
guess_index = 0

while attempts < max_attempts:
    attempts += 1
    
    # Simulate user guess
    if guess_index < len(simulated_guesses):
        guess = simulated_guesses[guess_index]
        print(f"  Attempt {attempts}: Guessing {guess}")
        guess_index += 1
    else:
        guess = secret_number  # Ensure we eventually get it right
    
    if guess == secret_number:
        print(f"  🎉 Congratulations! You guessed it in {attempts} attempts!")
        break
    elif guess < secret_number:
        print("  📈 Too low!")
    else:
        print("  📉 Too high!")
    
    if attempts == max_attempts:
        print(f"  😞 Sorry! The number was {secret_number}")

print()

# Example 8: Data processing with while loop
print("8. Data Processing:")
data = [12, 5, 8, 130, 44, 85, 9, 15, 200]
index = 0
large_numbers = []
small_numbers = []

print("Processing data:")
while index < len(data):
    current_value = data[index]
    
    if current_value > 50:
        large_numbers.append(current_value)
        category = "large"
    else:
        small_numbers.append(current_value)
        category = "small"
    
    print(f"  {current_value} -> {category}")
    index += 1

print(f"Large numbers (>50): {large_numbers}")
print(f"Small numbers (≤50): {small_numbers}")

print()

# Example 9: Infinite loop prevention
print("9. Safe Loop with Guards:")
def safe_loop_example():
    """Example of preventing infinite loops."""
    counter = 0
    max_iterations = 1000  # Safety guard
    
    while True:
        counter += 1
        
        # Safety check
        if counter > max_iterations:
            print(f"  ⚠️  Loop stopped at {max_iterations} iterations (safety guard)")
            break
        
        # Some condition that should eventually be true
        if counter > 5:  # This will break the loop
            print(f"  ✅ Normal exit at iteration {counter}")
            break
        
        print(f"  Iteration: {counter}")

safe_loop_example()
```

### Example 4: Advanced Control Flow Patterns

```python
"""
Advanced Control Flow Patterns
Combining conditionals and loops for complex logic
"""

print("🚀 ADVANCED CONTROL FLOW PATTERNS")
print("=" * 50)

# Example 1: Nested loops with conditions
print("1. Pattern Generation:")
def print_triangle(height):
    """Print a triangle pattern."""
    for row in range(1, height + 1):
        # Print spaces for alignment
        for space in range(height - row):
            print(" ", end="")
        
        # Print stars
        for star in range(row):
            print("* ", end="")
        
        print()  # New line

print("Triangle pattern:")
print_triangle(5)

print()

# Example 2: Menu-driven program structure
print("2. Menu-Driven Program:")
def calculator_menu():
    """Simple calculator with menu."""
    while True:
        print("\n📱 Calculator Menu:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")
        
        # Simulate user choice for demonstration
        choices = ["1", "2", "3", "4", "5"]
        import random
        choice = random.choice(choices)
        print(f"Selected choice: {choice}")
        
        if choice == "1":
            print("  Addition selected")
            # Would get numbers and add them
            result = 10 + 5  # Simulated
            print(f"  Result: {result}")
        elif choice == "2":
            print("  Subtraction selected")
            result = 10 - 5  # Simulated
            print(f"  Result: {result}")
        elif choice == "3":
            print("  Multiplication selected")
            result = 10 * 5  # Simulated
            print(f"  Result: {result}")
        elif choice == "4":
            print("  Division selected")
            result = 10 / 5  # Simulated
            print(f"  Result: {result}")
        elif choice == "5":
            print("  👋 Goodbye!")
            break
        else:
            print("  ❌ Invalid choice. Please try again.")
        
        # For demo, only run once
        break

calculator_menu()

print()

# Example 3: Data validation and processing
print("3. Data Validation and Processing:")
def process_student_scores(raw_scores):
    """Process and validate student scores."""
    valid_scores = []
    invalid_scores = []
    
    for i, score in enumerate(raw_scores):
        print(f"Processing score {i+1}: {score}")
        
        # Validation
        if isinstance(score, (int, float)):
            if 0 <= score <= 100:
                valid_scores.append(score)
                print(f"  ✅ Valid score: {score}")
            else:
                invalid_scores.append(score)
                print(f"  ❌ Score out of range: {score}")
        else:
            invalid_scores.append(score)
            print(f"  ❌ Invalid type: {score}")
    
    # Analysis of valid scores
    if valid_scores:
        average = sum(valid_scores) / len(valid_scores)
        highest = max(valid_scores)
        lowest = min(valid_scores)
        
        print(f"\n📊 Analysis of {len(valid_scores)} valid scores:")
        print(f"  Average: {average:.2f}")
        print(f"  Highest: {highest}")
        print(f"  Lowest: {lowest}")
        
        # Grade distribution
        grades = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
        for score in valid_scores:
            if score >= 90:
                grades["A"] += 1
            elif score >= 80:
                grades["B"] += 1
            elif score >= 70:
                grades["C"] += 1
            elif score >= 60:
                grades["D"] += 1
            else:
                grades["F"] += 1
        
        print("  Grade distribution:")
        for grade, count in grades.items():
            if count > 0:
                print(f"    {grade}: {count} students")
    
    if invalid_scores:
        print(f"\n❌ {len(invalid_scores)} invalid scores found:")
        for score in invalid_scores:
            print(f"  {score}")

# Test data processing
test_scores = [95, 87, 92, 105, -5, 78, "invalid", 88, 67, 94]
process_student_scores(test_scores)

print()

# Example 4: Search algorithms
print("4. Search Algorithms:")
def linear_search(data, target):
    """Linear search with detailed steps."""
    print(f"Searching for {target} in {data}")
    
    for index, value in enumerate(data):
        print(f"  Checking index {index}: {value}")
        if value == target:
            print(f"  ✅ Found {target} at index {index}")
            return index
    
    print(f"  ❌ {target} not found")
    return -1

def binary_search(sorted_data, target):
    """Binary search with detailed steps."""
    print(f"Binary search for {target} in {sorted_data}")
    
    left, right = 0, len(sorted_data) - 1
    steps = 0
    
    while left <= right:
        steps += 1
        mid = (left + right) // 2
        mid_value = sorted_data[mid]
        
        print(f"  Step {steps}: Checking middle index {mid} (value: {mid_value})")
        
        if mid_value == target:
            print(f"  ✅ Found {target} at index {mid} in {steps} steps")
            return mid
        elif mid_value < target:
            print(f"    {mid_value} < {target}, searching right half")
            left = mid + 1
        else:
            print(f"    {mid_value} > {target}, searching left half")
            right = mid - 1
    
    print(f"  ❌ {target} not found in {steps} steps")
    return -1

# Test searches
test_data = [3, 7, 12, 18, 25, 33, 41, 56, 72, 89]
linear_search(test_data[:5], 18)
print()
binary_search(test_data, 33)

print()

# Example 5: Algorithm complexity demonstration
print("5. Algorithm Timing Comparison:")
import time

def timing_comparison():
    """Compare different approaches to the same problem."""
    # Find all even numbers in a range
    n = 1000
    
    # Method 1: Simple loop
    start_time = time.time()
    evens_loop = []
    for i in range(n):
        if i % 2 == 0:
            evens_loop.append(i)
    loop_time = time.time() - start_time
    
    # Method 2: List comprehension
    start_time = time.time()
    evens_comprehension = [i for i in range(n) if i % 2 == 0]
    comprehension_time = time.time() - start_time
    
    # Method 3: Range with step
    start_time = time.time()
    evens_range = list(range(0, n, 2))
    range_time = time.time() - start_time
    
    print(f"Finding even numbers from 0 to {n-1}:")
    print(f"  Loop method: {loop_time:.6f} seconds")
    print(f"  List comprehension: {comprehension_time:.6f} seconds")
    print(f"  Range with step: {range_time:.6f} seconds")
    
    # Verify all methods produce same result
    if evens_loop == evens_comprehension == evens_range:
        print(f"  ✅ All methods found {len(evens_loop)} even numbers")
    else:
        print("  ❌ Methods produced different results!")

timing_comparison()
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

### Exercise 1: Hands-on: Control Flow: if-else, for loops, while loops

**Description**: Practical implementation of control flow: if-else, for loops, while loops

**Time Estimate**: 15-30 minutes

**Steps**:
1. Write conditional statements using if-elif-else
2. Create for loops to iterate over different data types
3. Implement while loops with proper termination conditions
4. Practice nested loops and loop control (break, continue)
5. Test edge cases and error conditions

**Expected Outcome**: Working implementation demonstrating control flow: if-else, for loops, while loops

---

## 💻 Code Examples

---

## ✅ Verification Tests

Run the following tests to verify your implementation:

### Test 1: Verify Control Flow: if-else, for loops, while loops Implementation

**Type**: unit_test | **Points**: 10

```python
import unittest

class TestControlFlowif-else,forloops,whileloops(unittest.TestCase):
    
    def test_basic_functionality(self):
        """Test basic functionality of Control Flow: if-else, for loops, while loops"""
        # Add your test implementation here
        self.assertTrue(True, "Basic functionality test")
    
    def test_edge_cases(self):
        """Test edge cases for Control Flow: if-else, for loops, while loops"""
        # Add edge case tests here
        self.assertTrue(True, "Edge cases test")
    
    def test_error_handling(self):
        """Test error handling for Control Flow: if-else, for loops, while loops"""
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

**Question**: Which of the following best describes Control Flow: if-else, for loops, while loops?

- A fundamental concept in Control Flow: if-else, for loops, while loops
- An advanced technique in Control Flow: if-else, for loops, while loops
- A tool used for Control Flow: if-else, for loops, while loops
- A framework for Control Flow: if-else, for loops, while loops

**Correct Answer**: A
**Explanation**: Explanation about Control Flow: if-else, for loops, while loops fundamentals

### Question 2 (15 points)

**Type**: practical

**Question**: Implement a simple example demonstrating Control Flow: if-else, for loops, while loops

**Requirements**:
- Use appropriate syntax for Control Flow: if-else, for loops, while loops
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

timing_comparison()

---

## ✅ Verification Tests

Run the following tests to verify your implementation:

### Test 1: Control Flow Logic Test

**Type**: Unit Test | **Points**: 15

```python
"""
Test script for control flow structures
Verifies understanding of conditionals and loops
"""

import unittest
from io import StringIO
import sys

class TestControlFlow(unittest.TestCase):
    """Test cases for control flow structures."""
    
    def test_conditional_statements(self):
        """Test if-elif-else logic."""
        
        def grade_calculator(score):
            """Calculate grade based on score."""
            if score >= 90:
                return "A"
            elif score >= 80:
                return "B"
            elif score >= 70:
                return "C"
            elif score >= 60:
                return "D"
            else:
                return "F"
        
        # Test various scores
        test_cases = [
            (95, "A"), (85, "B"), (75, "C"), (65, "D"), (55, "F"),
            (100, "A"), (80, "B"), (70, "C"), (60, "D"), (0, "F")
        ]
        
        for score, expected_grade in test_cases:
            with self.subTest(score=score):
                result = grade_calculator(score)
                self.assertEqual(result, expected_grade)
                print(f"✅ Score {score} -> Grade {result}")
        
        print("✅ Conditional statements test passed!")
    
    def test_for_loops(self):
        """Test for loop functionality."""
        
        # Test range-based loop
        result = []
        for i in range(1, 6):
            result.append(i * 2)
        expected = [2, 4, 6, 8, 10]
        self.assertEqual(result, expected)
        
        # Test list iteration
        fruits = ["apple", "banana", "orange"]
        result = []
        for fruit in fruits:
            result.append(fruit.upper())
        expected = ["APPLE", "BANANA", "ORANGE"]
        self.assertEqual(result, expected)
        
        # Test enumerate
        result = []
        for index, fruit in enumerate(fruits):
            result.append(f"{index}: {fruit}")
        expected = ["0: apple", "1: banana", "2: orange"]
        self.assertEqual(result, expected)
        
        print("✅ For loops test passed!")
    
    def test_while_loops(self):
        """Test while loop functionality."""
        
        # Test basic while loop
        count = 0
        total = 0
        while count < 5:
            count += 1
            total += count
        
        self.assertEqual(count, 5)
        self.assertEqual(total, 15)  # 1+2+3+4+5 = 15
        
        # Test while loop with break
        numbers = [1, 3, 5, 4, 7, 9]
        first_even = None
        index = 0
        
        while index < len(numbers):
            if numbers[index] % 2 == 0:
                first_even = numbers[index]
                break
            index += 1
        
        self.assertEqual(first_even, 4)
        
        print("✅ While loops test passed!")
    
    def test_nested_loops(self):
        """Test nested loop structures."""
        
        # Create multiplication table
        result = []
        for i in range(1, 4):
            row = []
            for j in range(1, 4):
                row.append(i * j)
            result.append(row)
        
        expected = [[1, 2, 3], [2, 4, 6], [3, 6, 9]]
        self.assertEqual(result, expected)
        
        print("✅ Nested loops test passed!")
    
    def test_loop_control(self):
        """Test break and continue statements."""
        
        # Test continue statement
        result = []
        for i in range(1, 11):
            if i % 2 == 0:
                continue
            result.append(i)
        
        expected = [1, 3, 5, 7, 9]  # Only odd numbers
        self.assertEqual(result, expected)
        
        # Test break statement
        result = []
        for i in range(1, 100):
            if i > 5:
                break
            result.append(i)
        
        expected = [1, 2, 3, 4, 5]
        self.assertEqual(result, expected)
        
        print("✅ Loop control test passed!")

def pattern_test():
    """Test pattern generation with nested loops."""
    print("\n🎨 Pattern Generation Test:")
    
    def create_triangle(height):
        """Create a triangle pattern."""
        result = []
        for i in range(1, height + 1):
            spaces = " " * (height - i)
            stars = "* " * i
            result.append(spaces + stars.rstrip())
        return result
    
    triangle = create_triangle(4)
    expected = [
        "   *",
        "  * *",
        " * * *",
        "* * * *"
    ]
    
    print("Generated triangle:")
    for line in triangle:
        print(f"  '{line}'")
    
    if triangle == expected:
        print("✅ Pattern generation test passed!")
        return True
    else:
        print("❌ Pattern generation test failed!")
        return False

def comprehensive_control_flow_test():
    """Run comprehensive control flow tests."""
    print("🧪 Control Flow Verification Tests")
    print("=" * 50)
    
    # Run unittest cases
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestControlFlow)
    
    stream = StringIO()
    runner = unittest.TextTestRunner(stream=stream, verbosity=0)
    result = runner.run(suite)
    
    # Run pattern test
    pattern_success = pattern_test()
    
    print("\n📊 Test Results:")
    print(f"   Unit tests run: {result.testsRun}")
    print(f"   Failures: {len(result.failures)}")
    print(f"   Errors: {len(result.errors)}")
    print(f"   Pattern test: {'✅ Passed' if pattern_success else '❌ Failed'}")
    
    if result.wasSuccessful() and pattern_success:
        print("\n🎉 All control flow tests passed!")
        return True
    else:
        print("\n❌ Some tests failed. Review the concepts and try again.")
        if result.failures:
            print("Failures:")
            for test, traceback in result.failures:
                print(f"  - {test}: {traceback}")
        if result.errors:
            print("Errors:")
            for test, traceback in result.errors:
                print(f"  - {test}: {traceback}")
        return False

if __name__ == "__main__":
    comprehensive_control_flow_test()
```

### Test 2: Interactive Menu System Test

**Type**: Integration Test | **Points**: 10

```python
"""
Test interactive control flow patterns
Simulates user interaction with menu systems
"""

def test_menu_system():
    """Test menu-driven program logic."""
    print("🍽️  Menu System Test")
    print("=" * 30)
    
    class SimpleCalculator:
        """Simple calculator to test control flow."""
        
        def __init__(self):
            self.result = 0
            self.operations_count = 0
        
        def add(self, a, b):
            self.operations_count += 1
            return a + b
        
        def subtract(self, a, b):
            self.operations_count += 1
            return a - b
        
        def multiply(self, a, b):
            self.operations_count += 1
            return a * b
        
        def divide(self, a, b):
            self.operations_count += 1
            if b != 0:
                return a / b
            else:
                return "Error: Division by zero"
        
        def get_stats(self):
            return f"Operations performed: {self.operations_count}"
    
    # Test calculator with simulated inputs
    calc = SimpleCalculator()
    test_operations = [
        ("add", 10, 5, 15),
        ("subtract", 20, 8, 12),
        ("multiply", 4, 7, 28),
        ("divide", 15, 3, 5.0),
        ("divide", 10, 0, "Error: Division by zero")
    ]
    
    print("Testing calculator operations:")
    all_passed = True
    
    for operation, a, b, expected in test_operations:
        if operation == "add":
            result = calc.add(a, b)
        elif operation == "subtract":
            result = calc.subtract(a, b)
        elif operation == "multiply":
            result = calc.multiply(a, b)
        elif operation == "divide":
            result = calc.divide(a, b)
        
        if result == expected:
            print(f"  ✅ {operation}({a}, {b}) = {result}")
        else:
            print(f"  ❌ {operation}({a}, {b}) = {result}, expected {expected}")
            all_passed = False
    
    print(f"\n📊 {calc.get_stats()}")
    
    if all_passed:
        print("✅ Menu system test passed!")
    else:
        print("❌ Menu system test failed!")
    
    return all_passed

def test_validation_loops():
    """Test input validation with loops."""
    print("\n🔍 Validation Test")
    print("=" * 25)
    
    def validate_age(age_str):
        """Validate age input."""
        try:
            age = int(age_str)
            if 0 <= age <= 150:
                return age, True, "Valid age"
            else:
                return None, False, "Age out of range (0-150)"
        except ValueError:
            return None, False, "Invalid number format"
    
    # Test various inputs
    test_inputs = ["25", "150", "0", "-5", "200", "abc", "25.5", ""]
    
    print("Testing age validation:")
    for test_input in test_inputs:
        age, is_valid, message = validate_age(test_input)
        status = "✅" if is_valid else "❌"
        print(f"  {status} '{test_input}' -> {message}")
    
    print("✅ Validation test completed!")
    return True

if __name__ == "__main__":
    print("🧪 Interactive Control Flow Tests")
    print("=" * 40)
    
    test1 = test_menu_system()
    test2 = test_validation_loops()
    
    if test1 and test2:
        print("\n🎉 All interactive tests passed!")
    else:
        print("\n⚠️  Some interactive tests need attention.")
```

---

## 🏆 Challenge

### Challenge: Adventure Game Engine

**Objective**: Create a text-based adventure game that demonstrates mastery of all control flow concepts

**Requirements**:

Build a Python program called `adventure_game.py` that implements:

1. **Game Structure**:
   - Player has health, inventory, and location
   - Multiple rooms/locations to explore
   - Items to collect and use
   - Simple combat system
   - Win/lose conditions

2. **Control Flow Features to Demonstrate**:
   - **Menu system** with input validation
   - **Game loop** using while loop
   - **Room navigation** using if-elif-else
   - **Inventory management** using for loops
   - **Combat system** with nested conditionals
   - **Random events** with probability-based conditions

3. **Game Components**:
   ```python
   # Player stats
   player = {
       "health": 100,
       "inventory": [],
       "location": "start",
       "score": 0
   }
   
   # Game world
   rooms = {
       "start": {
           "description": "You're in a dark forest...",
           "exits": ["north", "east"],
           "items": ["torch"]
       },
       # Add more rooms...
   }
   ```

4. **Required Game Features**:
   - At least 5 different rooms
   - 3 types of items (weapons, health potions, keys)
   - Combat with at least 2 enemy types
   - Inventory system with item usage
   - Save/load game state (bonus)

5. **Control Flow Requirements**:
   - Input validation loops for all user inputs
   - Nested loops for exploring multiple rooms
   - Complex conditionals for game logic
   - Break/continue for game flow control
   - At least one algorithm (pathfinding, scoring, etc.)

**Sample Game Flow**:
```
=== ADVENTURE GAME ===
You find yourself in a mysterious forest...

Health: 100 | Items: 0 | Score: 0

What do you want to do?
1. Look around
2. Check inventory
3. Move
4. Use item
5. Save game
6. Quit

> 1

You see a torch on the ground and paths leading north and east.
There's a strange noise coming from the north...

> 3

Where do you want to go?
1. North (towards the noise)
2. East (towards the light)

> 1

You enter a dark cave and encounter a goblin!
```

**Advanced Features** (Bonus):
- Random events and encounters
- Puzzle-solving mechanics
- Character progression system
- Multiple game endings
- ASCII art for locations
- Sound effects (using system beeps)

**Testing Requirements**:
- Create unit tests for each major function
- Test all possible game paths
- Validate input handling
- Test edge cases (empty inventory, no health, etc.)

---

## 💡 Tips and Best Practices

### 🎯 Conditional Statements Best Practices

1. **Use clear and readable conditions**:
   ```python
   # Good - explicit and readable
   if age >= 18 and has_license and not has_violations:
       allow_driving = True
   
   # Avoid - complex nested conditions
   if age >= 18:
       if has_license:
           if not has_violations:
               allow_driving = True
   ```

2. **Leverage elif for mutually exclusive conditions**:
   ```python
   # Good - clear decision tree
   if score >= 90:
       grade = "A"
   elif score >= 80:
       grade = "B"
   elif score >= 70:
       grade = "C"
   else:
       grade = "F"
   
   # Avoid - multiple if statements
   if score >= 90:
       grade = "A"
   if score >= 80 and score < 90:  # Redundant check
       grade = "B"
   ```

3. **Use guard clauses for early returns**:
   ```python
   def process_user(user):
       # Guard clauses
       if not user:
           return "No user provided"
       
       if not user.is_active:
           return "User inactive"
       
       # Main logic here
       return process_active_user(user)
   ```

### 🔄 Loop Optimization Tips

1. **Choose the right loop type**:
   ```python
   # Use for loop when you know the iterations
   for i in range(10):
       print(i)
   
   # Use while loop for condition-based iteration
   while user_input != "quit":
       user_input = input("Enter command: ")
   
   # Use for loop for collections
   for item in collection:
       process(item)
   ```

2. **Avoid modifying lists while iterating**:
   ```python
   # Problem - modifying list during iteration
   items = [1, 2, 3, 4, 5]
   for item in items:
       if item % 2 == 0:
           items.remove(item)  # Don't do this!
   
   # Solution 1 - iterate backwards
   for i in range(len(items) - 1, -1, -1):
       if items[i] % 2 == 0:
           items.pop(i)
   
   # Solution 2 - create new list
   items = [item for item in items if item % 2 != 0]
   ```

3. **Use enumerate when you need both index and value**:
   ```python
   # Good
   for index, value in enumerate(my_list):
       print(f"{index}: {value}")
   
   # Avoid
   for i in range(len(my_list)):
       print(f"{i}: {my_list[i]}")
   ```

### 🎮 Loop Control Best Practices

1. **Use break and continue strategically**:
   ```python
   # Good use of continue
   for num in range(1, 101):
       if num % 15 == 0:
           print("FizzBuzz")
       elif num % 3 == 0:
           print("Fizz")
       elif num % 5 == 0:
           print("Buzz")
       else:
           print(num)
   
   # Using continue to skip processing
   for user in users:
       if not user.is_active:
           continue  # Skip inactive users
       
       process_user(user)
   ```

2. **Avoid deeply nested loops**:
   ```python
   # If you have deep nesting, consider functions
   def process_matrix(matrix):
       for row in matrix:
           for cell in row:
               if is_valid_cell(cell):
                   result = complex_calculation(cell)
                   store_result(result)
   
   # Instead of:
   # for i in range(len(matrix)):
   #     for j in range(len(matrix[i])):
   #         for k in range(len(matrix[i][j])):
   #             # ... deeply nested logic
   ```

3. **Use else clause with loops when appropriate**:
   ```python
   # Search with for-else
   for item in items:
       if item.matches_criteria():
           found_item = item
           break
   else:
       print("No matching item found")
   
   # Validation with while-else
   attempts = 0
   while attempts < max_attempts:
       if try_operation():
           break
       attempts += 1
   else:
       print("Operation failed after maximum attempts")
   ```

### ⚡ Performance Considerations

1. **Minimize work inside loops**:
   ```python
   # Good - calculate once outside loop
   upper_bound = len(data) * 2
   for item in data:
       if item < upper_bound:
           process(item)
   
   # Avoid - calculating every iteration
   for item in data:
       if item < len(data) * 2:  # Calculated every time
           process(item)
   ```

2. **Use appropriate data structures**:
   ```python
   # For membership testing, use sets
   valid_codes = {"A", "B", "C", "D"}  # Set for O(1) lookup
   
   for code in user_codes:
       if code in valid_codes:  # Fast lookup
           process_code(code)
   
   # Avoid list for frequent membership testing
   # valid_codes = ["A", "B", "C", "D"]  # O(n) lookup
   ```

3. **Consider list comprehensions for simple operations**:
   ```python
   # List comprehension (often faster)
   squares = [x**2 for x in range(10)]
   
   # Equivalent loop
   squares = []
   for x in range(10):
       squares.append(x**2)
   ```

### 🐛 Common Pitfalls and How to Avoid Them

1. **Off-by-one errors**:
   ```python
   # Common mistake - range is exclusive of end
   for i in range(10):  # Goes from 0 to 9, not 1 to 10
       print(i)
   
   # If you want 1 to 10:
   for i in range(1, 11):
       print(i)
   ```

2. **Infinite loops**:
   ```python
   # Always ensure loop variable changes
   count = 0
   while count < 10:
       print(count)
       count += 1  # Don't forget this!
   
   # Or add safety guards
   iterations = 0
   while condition and iterations < 1000:
       # ... loop body
       iterations += 1
   ```

3. **Variable scope in loops**:
   ```python
   # Be aware that loop variables persist
   for i in range(5):
       pass
   
   print(i)  # i is still accessible and equals 4
   
   # Use underscore for unused loop variables
   for _ in range(5):
       print("Hello")
   ```

### 🔬 Debugging Control Flow

1. **Add debug prints**:
   ```python
   for i, item in enumerate(data):
       print(f"Processing item {i}: {item}")  # Debug line
       if complex_condition(item):
           print(f"  Condition met for {item}")  # Debug line
           process_item(item)
   ```

2. **Use assert statements for assumptions**:
   ```python
   def process_list(items):
       assert isinstance(items, list), "Expected list input"
       assert len(items) > 0, "List cannot be empty"
       
       for item in items:
           assert item is not None, f"Found None item at position"
           process_item(item)
   ```

3. **Test edge cases**:
   ```python
   # Test with empty collections
   for item in []:  # Should handle gracefully
       process(item)
   
   # Test with single items
   for item in [single_item]:
       process(item)
   
   # Test boundary conditions
   for i in range(0, 1):  # Only one iteration
       process(i)
   ```

---

**🎉 Congratulations!** You have mastered Python's control flow structures! These are the building blocks that will allow you to create complex, interactive, and intelligent programs.

---

*Next Lab: [Lab 04 - Data Structures (Lists, Tuples, Dictionaries, Sets)](lab_04_Data_Structures_Lists_Tuples.md)*
