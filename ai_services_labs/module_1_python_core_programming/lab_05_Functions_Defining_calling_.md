# Lab 05: Functions - Defining, Calling, Parameters, and Advanced Concepts

## 📋 Lab Information

- **Module**: Module 1 - Python Core Programming
- **Lab Number**: 05
- **Difficulty Level**: Beginner to Intermediate
- **Estimated Time**: 2.5-3 hours
- **Prerequisites**: Labs 01-04 (Environment, Syntax, Control Flow, Data Structures)
- **Created**: 2025-01-06

---

## 🎯 Learning Objectives

By the end of this lab, you will be able to:

1. **Master function fundamentals**: Define, call, and understand function anatomy
2. **Work with parameters and arguments**: Positional, keyword, default, *args, **kwargs
3. **Understand scope and lifetime**: Local, global, nonlocal variables and LEGB rule
4. **Implement advanced patterns**: Closures, decorators, lambda functions, and recursion
5. **Apply best practices**: Documentation, error handling, and performance optimization
6. **Build real-world applications**: Using functions to create modular, reusable code

---

## 📚 Prerequisites

**Required Knowledge:**
- Python basic syntax and data types (Lab 02)
- Control flow structures (Lab 03)
- Data structures: lists, dicts, sets, tuples (Lab 04)

**Required Software:**
- Python 3.8+ development environment (Lab 01)
- VS Code or preferred IDE with debugging capabilities
- Understanding of Python modules and imports

**Verify Prerequisites:**
```python
# Run this to ensure you're ready for functions
def check_prerequisites():
    """Verify prerequisite knowledge."""
    
    # Test data structures
    data_test = {
        "list": [1, 2, 3],
        "dict": {"key": "value"},
        "set": {1, 2, 3},
        "tuple": (1, 2, 3)
    }
    
    # Test control flow
    result = []
    for i in range(5):
        if i % 2 == 0:
            result.append(i**2)
    
    print(f"✅ Data structures: {len(data_test)} types tested")
    print(f"✅ Control flow: {result}")
    print(f"✅ Ready to master functions!")
    
    return True

# Verify readiness
check_prerequisites()
```

---

## 🔧 Environment Setup

### Function Development Environment

```python
# Set up our function laboratory
import inspect
import time
import functools
from typing import Callable, Any, List, Dict, Optional
import sys

def setup_function_lab():
    """Set up environment for function development and testing."""
    
    print("🔧 Function Lab Setup")
    print("=" * 25)
    
    # Test function definition and calling
    def hello_world():
        return "Hello, Functions!"
    
    # Test function introspection
    print(f"✅ Function name: {hello_world.__name__}")
    print(f"✅ Function type: {type(hello_world)}")
    print(f"✅ Function callable: {callable(hello_world)}")
    print(f"✅ Function result: {hello_world()}")
    
    # Test advanced function features
    def test_function(a, b=10, *args, **kwargs):
        """Test function with various parameter types."""
        return f"a={a}, b={b}, args={args}, kwargs={kwargs}"
    
    result = test_function(1, 2, 3, 4, key1="value1", key2="value2")
    print(f"✅ Advanced parameters: {result}")
    
    # Test function inspection
    sig = inspect.signature(test_function)
    print(f"✅ Function signature: {sig}")
    
    print("\n🎉 Function lab ready!")
    return True

# Initialize lab
setup_function_lab()
```

### Development Tools Setup

```python
def setup_debugging_tools():
    """Set up tools for function development and debugging."""
    
    print("\n🛠️ Development Tools")
    print("=" * 22)
    
    # Function timer decorator
    def timer(func):
        """Time function execution."""
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            start = time.time()
            result = func(*args, **kwargs)
            end = time.time()
            print(f"⏱️  {func.__name__} took {end - start:.6f} seconds")
            return result
        return wrapper
    
    # Function tracer decorator
    def tracer(func):
        """Trace function calls."""
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            print(f"🔍 Calling {func.__name__} with args={args}, kwargs={kwargs}")
            result = func(*args, **kwargs)
            print(f"🔍 {func.__name__} returned {result}")
            return result
        return wrapper
    
    # Test the decorators
    @timer
    @tracer
    def sample_function(x, y=10):
        """Sample function for testing tools."""
        time.sleep(0.001)  # Simulate work
        return x + y
    
    result = sample_function(5, y=15)
    print(f"✅ Tools working! Result: {result}")
    
    return timer, tracer

# Set up tools
timer, tracer = setup_debugging_tools()
```

---

## 📖 Core Concepts Overview

### Function Anatomy

```python
def anatomy_demonstration():
    """Demonstrate the complete anatomy of Python functions."""
    
    print("🔬 Function Anatomy")
    print("=" * 20)
    
    def complete_function(
        required_param,           # Required positional parameter
        default_param="default",  # Parameter with default value
        *args,                   # Variable positional arguments
        keyword_only_param,      # Keyword-only parameter
        **kwargs                 # Variable keyword arguments
    ):
        """
        Complete function demonstrating all parameter types.
        
        Args:
            required_param: A required parameter
            default_param: Parameter with default value
            *args: Variable positional arguments
            keyword_only_param: Must be passed as keyword
            **kwargs: Variable keyword arguments
            
        Returns:
            dict: Summary of all parameters
        """
        
        # Function body
        result = {
            "required": required_param,
            "default": default_param,
            "args": args,
            "keyword_only": keyword_only_param,
            "kwargs": kwargs
        }
        
        return result
    
    # Demonstrate function call
    result = complete_function(
        "required_value",
        "custom_default",
        "extra1", "extra2",
        keyword_only_param="keyword_value",
        extra_kw1="value1",
        extra_kw2="value2"
    )
    
    print("Function components:")
    for key, value in result.items():
        print(f"  {key}: {value}")
    
    # Function metadata
    print(f"\nFunction metadata:")
    print(f"  Name: {complete_function.__name__}")
    print(f"  Docstring: {complete_function.__doc__[:50]}...")
    print(f"  Module: {complete_function.__module__}")
    print(f"  Signature: {inspect.signature(complete_function)}")
    
    return complete_function

# Demonstrate anatomy
demo_function = anatomy_demonstration()
```

### Function Types and Patterns

```python
def function_types_overview():
    """Overview of different function types and patterns."""
    
    print("\n🎭 Function Types and Patterns")
    print("=" * 35)
    
    # 1. Simple functions
    def simple_function():
        """Simple function with no parameters."""
        return "Simple function result"
    
    # 2. Functions with parameters
    def parametrized_function(x, y):
        """Function with required parameters."""
        return x + y
    
    # 3. Functions with default parameters
    def default_params_function(x, y=10):
        """Function with default parameters."""
        return x * y
    
    # 4. Functions with variable arguments
    def varargs_function(*args):
        """Function accepting variable arguments."""
        return sum(args)
    
    # 5. Functions with keyword arguments
    def kwargs_function(**kwargs):
        """Function accepting keyword arguments."""
        return list(kwargs.keys())
    
    # 6. Lambda functions (anonymous)
    lambda_function = lambda x: x**2
    
    # 7. Nested functions
    def outer_function(x):
        """Function containing nested function."""
        def inner_function(y):
            return x + y
        return inner_function
    
    # 8. Higher-order functions (functions that take/return functions)
    def higher_order_function(func, value):
        """Function that takes another function as parameter."""
        return func(value)
    
    # Demonstrate each type
    functions_demo = {
        "Simple": simple_function(),
        "Parametrized": parametrized_function(5, 3),
        "Default params": default_params_function(7),
        "Varargs": varargs_function(1, 2, 3, 4),
        "Kwargs": kwargs_function(a=1, b=2, c=3),
        "Lambda": lambda_function(4),
        "Nested": outer_function(10)(5),
        "Higher-order": higher_order_function(lambda x: x*2, 6)
    }
    
    print("Function type demonstrations:")
    for func_type, result in functions_demo.items():
        print(f"  {func_type}: {result}")
    
    return functions_demo

# Show function types
function_types = function_types_overview()

---

## 📝 Section 1: Function Fundamentals

### Exercise 1: Basic Function Definition and Calling

```python
def exercise_1_basic_functions():
    """Exercise 1: Master basic function definition and calling."""
    
    print("🏋️ Exercise 1: Basic Functions")
    print("=" * 32)
    
    # Task 1: Define simple functions
    print("Task 1: Simple function definitions")
    
    def greet():
        """Simple function with no parameters."""
        return "Hello, World!"
    
    def get_current_year():
        """Function that returns current year."""
        import datetime
        return datetime.datetime.now().year
    
    def calculate_area_rectangle(length, width):
        """Function with two required parameters."""
        return length * width
    
    def calculate_area_circle(radius):
        """Function with one required parameter."""
        import math
        return math.pi * radius**2
    
    # Test the functions
    print(f"   Greeting: {greet()}")
    print(f"   Current year: {get_current_year()}")
    print(f"   Rectangle area (5x3): {calculate_area_rectangle(5, 3)}")
    print(f"   Circle area (r=4): {calculate_area_circle(4):.2f}")
    
    # Task 2: Functions with different return types
    print("\nTask 2: Different return types")
    
    def get_user_info():
        """Function returning a dictionary."""
        return {
            "name": "Alice",
            "age": 30,
            "city": "New York"
        }
    
    def get_fibonacci_sequence(n):
        """Function returning a list."""
        sequence = [0, 1]
        for i in range(2, n):
            sequence.append(sequence[i-1] + sequence[i-2])
        return sequence[:n]
    
    def check_even_odd(number):
        """Function returning a tuple."""
        is_even = number % 2 == 0
        return number, "even" if is_even else "odd", is_even
    
    def get_prime_numbers(limit):
        """Function returning a set."""
        primes = set()
        for num in range(2, limit + 1):
            is_prime = True
            for i in range(2, int(num**0.5) + 1):
                if num % i == 0:
                    is_prime = False
                    break
            if is_prime:
                primes.add(num)
        return primes
    
    # Test different return types
    print(f"   User info: {get_user_info()}")
    print(f"   Fibonacci(8): {get_fibonacci_sequence(8)}")
    print(f"   Number check(7): {check_even_odd(7)}")
    print(f"   Primes up to 20: {sorted(get_prime_numbers(20))}")
    
    # Task 3: Functions with no return (procedures)
    print("\nTask 3: Procedure functions (no return)")
    
    def display_banner(title, width=40):
        """Procedure that displays a banner."""
        border = "*" * width
        print(border)
        print(f"*{title.center(width-2)}*")
        print(border)
    
    def log_message(message, level="INFO"):
        """Procedure that logs a message."""
        import datetime
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] {level}: {message}")
    
    def print_multiplication_table(number, max_multiplier=10):
        """Procedure that prints multiplication table."""
        print(f"\n   Multiplication table for {number}:")
        for i in range(1, max_multiplier + 1):
            print(f"     {number} × {i} = {number * i}")
    
    # Test procedures
    display_banner("Function Lab")
    log_message("Starting function exercises")
    print_multiplication_table(7, 5)
    
    return greet, calculate_area_rectangle, get_user_info

# Run Exercise 1
greet_func, area_func, user_func = exercise_1_basic_functions()
```

### Exercise 2: Function Parameters and Arguments

```python
def exercise_2_parameters_arguments():
    """Exercise 2: Master function parameters and arguments."""
    
    print("\n🎯 Exercise 2: Parameters & Arguments")
    print("=" * 38)
    
    # Task 1: Required vs Optional parameters
    print("Task 1: Required vs Optional parameters")
    
    def create_user_profile(name, age, email=None, phone=None, active=True):
        """Create user profile with required and optional parameters."""
        profile = {
            "name": name,
            "age": age,
            "active": active,
            "created_at": "2025-01-06"  # Simplified
        }
        
        if email:
            profile["email"] = email
        if phone:
            profile["phone"] = phone
        
        return profile
    
    def calculate_discount(price, discount_percent=10, member_discount=0):
        """Calculate price with discounts."""
        base_discount = price * (discount_percent / 100)
        member_disc = price * (member_discount / 100)
        final_price = price - base_discount - member_disc
        
        return {
            "original_price": price,
            "base_discount": base_discount,
            "member_discount": member_disc,
            "final_price": final_price,
            "total_savings": base_discount + member_disc
        }
    
    # Test required vs optional
    profile1 = create_user_profile("Alice", 30)
    profile2 = create_user_profile("Bob", 25, "bob@email.com", "555-0123")
    
    print(f"   Profile 1 (minimal): {profile1}")
    print(f"   Profile 2 (complete): {profile2}")
    
    discount1 = calculate_discount(100)  # Default discount
    discount2 = calculate_discount(100, 15, 5)  # Custom discounts
    
    print(f"   Discount 1: ${discount1['final_price']:.2f} (saved ${discount1['total_savings']:.2f})")
    print(f"   Discount 2: ${discount2['final_price']:.2f} (saved ${discount2['total_savings']:.2f})")
    
    # Task 2: Positional vs Keyword arguments
    print("\nTask 2: Positional vs Keyword arguments")
    
    def format_address(street, city, state, zip_code, country="USA"):
        """Format an address string."""
        return f"{street}, {city}, {state} {zip_code}, {country}"
    
    def calculate_compound_interest(principal, rate, time, compounds_per_year=1):
        """Calculate compound interest."""
        amount = principal * (1 + rate / compounds_per_year) ** (compounds_per_year * time)
        interest = amount - principal
        return {
            "principal": principal,
            "final_amount": amount,
            "interest_earned": interest,
            "rate": rate,
            "time": time,
            "compounds_per_year": compounds_per_year
        }
    
    # Different ways to call functions
    address1 = format_address("123 Main St", "New York", "NY", "10001")
    address2 = format_address(
        street="456 Oak Ave",
        city="Los Angeles", 
        state="CA",
        zip_code="90210",
        country="USA"
    )
    address3 = format_address("789 Pine Rd", "Chicago", state="IL", zip_code="60601")
    
    print(f"   Address 1 (positional): {address1}")
    print(f"   Address 2 (keyword): {address2}")
    print(f"   Address 3 (mixed): {address3}")
    
    # Interest calculations
    interest1 = calculate_compound_interest(1000, 0.05, 10)  # Simple
    interest2 = calculate_compound_interest(1000, 0.05, 10, compounds_per_year=4)  # Quarterly
    interest3 = calculate_compound_interest(
        principal=1000,
        rate=0.05,
        time=10,
        compounds_per_year=12  # Monthly
    )
    
    print(f"   Annual compounding: ${interest1['final_amount']:.2f}")
    print(f"   Quarterly compounding: ${interest2['final_amount']:.2f}")
    print(f"   Monthly compounding: ${interest3['final_amount']:.2f}")
    
    # Task 3: Argument unpacking
    print("\nTask 3: Argument unpacking")
    
    def process_coordinates(x, y, z=0):
        """Process 3D coordinates."""
        distance = (x**2 + y**2 + z**2)**0.5
        return {
            "coordinates": (x, y, z),
            "distance_from_origin": distance,
            "is_2d": z == 0
        }
    
    def create_report(title, *sections, **metadata):
        """Create a report with variable sections and metadata."""
        report = {
            "title": title,
            "sections": list(sections),
            "metadata": metadata,
            "section_count": len(sections)
        }
        return report
    
    # Argument unpacking examples
    point_2d = (5, 3)
    point_3d = (2, 4, 6)
    
    result_2d = process_coordinates(*point_2d)
    result_3d = process_coordinates(*point_3d)
    
    print(f"   2D point {point_2d}: distance = {result_2d['distance_from_origin']:.2f}")
    print(f"   3D point {point_3d}: distance = {result_3d['distance_from_origin']:.2f}")
    
    # Dictionary unpacking
    report_data = {
        "author": "Alice",
        "date": "2025-01-06",
        "version": "1.0"
    }
    
    report = create_report(
        "Annual Sales Report",
        "Executive Summary",
        "Financial Analysis", 
        "Market Trends",
        **report_data
    )
    
    print(f"   Report: {report['title']} with {report['section_count']} sections")
    print(f"   Metadata: {report['metadata']}")
    
    return create_user_profile, calculate_compound_interest

# Run Exercise 2
profile_func, interest_func = exercise_2_parameters_arguments()
```

### Exercise 3: Variable Arguments (*args and **kwargs)

```python
def exercise_3_variable_arguments():
    """Exercise 3: Master *args and **kwargs."""
    
    print("\n🌟 Exercise 3: Variable Arguments")
    print("=" * 35)
    
    # Task 1: *args - Variable positional arguments
    print("Task 1: *args (Variable positional arguments)")
    
    def calculate_sum(*numbers):
        """Calculate sum of any number of arguments."""
        if not numbers:
            return 0
        
        total = sum(numbers)
        count = len(numbers)
        average = total / count
        
        return {
            "numbers": numbers,
            "sum": total,
            "count": count,
            "average": average,
            "min": min(numbers),
            "max": max(numbers)
        }
    
    def concatenate_strings(*strings, separator=" "):
        """Concatenate any number of strings."""
        if not strings:
            return ""
        
        result = separator.join(strings)
        return {
            "original_strings": strings,
            "concatenated": result,
            "separator": separator,
            "total_length": len(result)
        }
    
    def find_common_elements(*lists):
        """Find common elements across multiple lists."""
        if not lists:
            return set()
        
        common = set(lists[0])
        for lst in lists[1:]:
            common = common.intersection(set(lst))
        
        return {
            "input_lists": lists,
            "common_elements": list(common),
            "common_count": len(common)
        }
    
    # Test *args functions
    sum_result1 = calculate_sum(1, 2, 3, 4, 5)
    sum_result2 = calculate_sum(10, 20)
    sum_result3 = calculate_sum()  # No arguments
    
    print(f"   Sum of 1,2,3,4,5: {sum_result1['sum']} (avg: {sum_result1['average']:.1f})")
    print(f"   Sum of 10,20: {sum_result2['sum']} (avg: {sum_result2['average']:.1f})")
    print(f"   Sum of nothing: {sum_result3['sum']}")
    
    concat1 = concatenate_strings("Hello", "World", "Python")
    concat2 = concatenate_strings("Apple", "Banana", "Cherry", separator=", ")
    
    print(f"   Concat 1: '{concat1['concatenated']}'")
    print(f"   Concat 2: '{concat2['concatenated']}'")
    
    common = find_common_elements([1, 2, 3, 4], [2, 3, 4, 5], [3, 4, 5, 6])
    print(f"   Common elements: {common['common_elements']}")
    
    # Task 2: **kwargs - Variable keyword arguments
    print("\nTask 2: **kwargs (Variable keyword arguments)")
    
    def create_database_connection(**config):
        """Create database connection with flexible configuration."""
        defaults = {
            "host": "localhost",
            "port": 5432,
            "database": "mydb",
            "username": "user",
            "password": "password",
            "timeout": 30,
            "ssl": False
        }
        
        # Merge defaults with provided config
        connection_config = {**defaults, **config}
        
        return {
            "connection_string": f"{connection_config['username']}@{connection_config['host']}:{connection_config['port']}/{connection_config['database']}",
            "config": connection_config,
            "provided_options": list(config.keys()),
            "using_defaults": list(set(defaults.keys()) - set(config.keys()))
        }
    
    def style_text(text, **styles):
        """Apply various styling options to text."""
        result = text
        applied_styles = []
        
        if styles.get("uppercase", False):
            result = result.upper()
            applied_styles.append("uppercase")
        
        if styles.get("bold", False):
            result = f"**{result}**"
            applied_styles.append("bold")
        
        if styles.get("italic", False):
            result = f"_{result}_"
            applied_styles.append("italic")
        
        if "color" in styles:
            result = f"[{styles['color']}]{result}[/{styles['color']}]"
            applied_styles.append(f"color:{styles['color']}")
        
        if "prefix" in styles:
            result = f"{styles['prefix']}{result}"
            applied_styles.append(f"prefix:{styles['prefix']}")
        
        if "suffix" in styles:
            result = f"{result}{styles['suffix']}"
            applied_styles.append(f"suffix:{styles['suffix']}")
        
        return {
            "original": text,
            "styled": result,
            "applied_styles": applied_styles
        }
    
    def analyze_data(**data):
        """Analyze any kind of data passed as keyword arguments."""
        analysis = {
            "total_fields": len(data),
            "field_names": list(data.keys()),
            "data_types": {},
            "numeric_fields": [],
            "string_fields": [],
            "list_fields": [],
            "dict_fields": []
        }
        
        for key, value in data.items():
            data_type = type(value).__name__
            analysis["data_types"][key] = data_type
            
            if isinstance(value, (int, float)):
                analysis["numeric_fields"].append(key)
            elif isinstance(value, str):
                analysis["string_fields"].append(key)
            elif isinstance(value, list):
                analysis["list_fields"].append(key)
            elif isinstance(value, dict):
                analysis["dict_fields"].append(key)
        
        return analysis
    
    # Test **kwargs functions
    db1 = create_database_connection()  # All defaults
    db2 = create_database_connection(host="prod-server", port=3306, ssl=True)
    
    print(f"   DB1 (defaults): {db1['connection_string']}")
    print(f"   DB1 using defaults: {db1['using_defaults']}")
    print(f"   DB2 (custom): {db2['connection_string']}")
    print(f"   DB2 provided: {db2['provided_options']}")
    
    style1 = style_text("Hello World", bold=True, color="blue")
    style2 = style_text("Python", uppercase=True, italic=True, prefix=">>> ", suffix=" <<<")
    
    print(f"   Style1: '{style1['styled']}' (styles: {style1['applied_styles']})")
    print(f"   Style2: '{style2['styled']}' (styles: {style2['applied_styles']})")
    
    analysis = analyze_data(
        name="Alice",
        age=30,
        scores=[85, 92, 78],
        address={"city": "New York", "state": "NY"},
        salary=75000.50
    )
    
    print(f"   Data analysis: {analysis['total_fields']} fields")
    print(f"   Numeric: {analysis['numeric_fields']}")
    print(f"   String: {analysis['string_fields']}")
    print(f"   List: {analysis['list_fields']}")
    print(f"   Dict: {analysis['dict_fields']}")
    
    # Task 3: Combining *args and **kwargs
    print("\nTask 3: Combining *args and **kwargs")
    
    def flexible_logger(level, *messages, **options):
        """Flexible logging function combining *args and **kwargs."""
        import datetime
        
        # Default options
        defaults = {
            "timestamp": True,
            "separator": " | ",
            "prefix": "",
            "suffix": "",
            "uppercase": False
        }
        
        # Merge options
        config = {**defaults, **options}
        
        # Build log message
        message = config["separator"].join(str(msg) for msg in messages)
        
        if config["uppercase"]:
            message = message.upper()
        
        if config["prefix"]:
            message = f"{config['prefix']}{message}"
        
        if config["suffix"]:
            message = f"{message}{config['suffix']}"
        
        if config["timestamp"]:
            timestamp = datetime.datetime.now().strftime("%H:%M:%S")
            message = f"[{timestamp}] {message}"
        
        log_entry = f"{level}: {message}"
        print(f"   {log_entry}")
        
        return {
            "level": level,
            "messages": messages,
            "options": options,
            "final_message": log_entry
        }
    
    def process_request(endpoint, *path_segments, **parameters):
        """Process a web request with path segments and parameters."""
        # Build full path
        full_path = "/" + "/".join([endpoint] + list(path_segments))
        
        # Build query string
        query_parts = [f"{key}={value}" for key, value in parameters.items()]
        query_string = "&".join(query_parts) if query_parts else ""
        
        full_url = full_path
        if query_string:
            full_url += f"?{query_string}"
        
        return {
            "endpoint": endpoint,
            "path_segments": path_segments,
            "parameters": parameters,
            "full_path": full_path,
            "query_string": query_string,
            "full_url": full_url
        }
    
    # Test combined functions
    log1 = flexible_logger("INFO", "User logged in", "Session started")
    log2 = flexible_logger("ERROR", "Database error", "Connection failed", 
                          timestamp=False, separator=" - ", prefix=">>> ")
    
    request1 = process_request("api", "users", "123")
    request2 = process_request("api", "posts", "search", q="python", limit=10, page=1)
    
    print(f"   Request1: {request1['full_url']}")
    print(f"   Request2: {request2['full_url']}")
    
    return calculate_sum, style_text, flexible_logger

# Run Exercise 3
sum_func, style_func, logger_func = exercise_3_variable_arguments()

---

## 🔍 Section 2: Scope and Lifetime

### Exercise 4: Understanding Variable Scope

```python
def exercise_4_variable_scope():
    """Exercise 4: Master variable scope and the LEGB rule."""
    
    print("\n🔍 Exercise 4: Variable Scope")
    print("=" * 30)
    
    # Task 1: Local vs Global scope
    print("Task 1: Local vs Global scope")
    
    # Global variables
    global_counter = 0
    global_message = "This is global"
    
    def demonstrate_local_scope():
        """Demonstrate local variable scope."""
        # Local variables
        local_counter = 10
        local_message = "This is local"
        
        print(f"   Inside function - local_counter: {local_counter}")
        print(f"   Inside function - local_message: {local_message}")
        print(f"   Inside function - global_counter: {global_counter}")
        print(f"   Inside function - global_message: {global_message}")
        
        return local_counter, local_message
    
    def modify_global_variable():
        """Demonstrate modifying global variables."""
        global global_counter
        global_counter += 1
        
        # This creates a new local variable, doesn't modify global
        global_message = "Modified locally"
        
        print(f"   Modified global_counter to: {global_counter}")
        print(f"   Local global_message: {global_message}")
    
    print(f"   Before function call - global_counter: {global_counter}")
    local_vals = demonstrate_local_scope()
    
    print(f"   After function call - global_counter: {global_counter}")
    # print(f"   local_counter: {local_counter}")  # This would cause NameError
    
    modify_global_variable()
    print(f"   After modify function - global_counter: {global_counter}")
    print(f"   Global global_message unchanged: {global_message}")
    
    # Task 2: Enclosing scope (closures)
    print("\nTask 2: Enclosing scope (closures)")
    
    def create_counter(initial_value=0):
        """Create a counter function with enclosing scope."""
        count = initial_value
        
        def increment(step=1):
            nonlocal count  # Refers to enclosing scope variable
            count += step
            return count
        
        def decrement(step=1):
            nonlocal count
            count -= step
            return count
        
        def get_count():
            return count
        
        def reset(value=initial_value):
            nonlocal count
            count = value
            return count
        
        # Return a dictionary of functions
        return {
            "increment": increment,
            "decrement": decrement,
            "get_count": get_count,
            "reset": reset
        }
    
    def create_bank_account(initial_balance=0):
        """Create a bank account with closure."""
        balance = initial_balance
        transaction_history = []
        
        def deposit(amount):
            nonlocal balance
            if amount > 0:
                balance += amount
                transaction_history.append(f"Deposit: +${amount}")
                return balance
            else:
                return "Invalid deposit amount"
        
        def withdraw(amount):
            nonlocal balance
            if 0 < amount <= balance:
                balance -= amount
                transaction_history.append(f"Withdrawal: -${amount}")
                return balance
            else:
                return "Invalid withdrawal amount or insufficient funds"
        
        def get_balance():
            return balance
        
        def get_history():
            return transaction_history.copy()
        
        return {
            "deposit": deposit,
            "withdraw": withdraw,
            "get_balance": get_balance,
            "get_history": get_history
        }
    
    # Test closures
    counter1 = create_counter(5)
    counter2 = create_counter(100)
    
    print(f"   Counter1 initial: {counter1['get_count']()}")
    print(f"   Counter1 increment: {counter1['increment']()}")
    print(f"   Counter1 increment by 5: {counter1['increment'](5)}")
    
    print(f"   Counter2 initial: {counter2['get_count']()}")
    print(f"   Counter2 decrement: {counter2['decrement']()}")
    
    # Bank account example
    account = create_bank_account(1000)
    
    print(f"   Account balance: ${account['get_balance']()}")
    print(f"   After deposit $500: ${account['deposit'](500)}")
    print(f"   After withdrawal $200: ${account['withdraw'](200)}")
    print(f"   Transaction history: {account['get_history']()}")
    
    # Task 3: LEGB Rule demonstration
    print("\nTask 3: LEGB Rule (Local, Enclosing, Global, Built-in)")
    
    # Built-in scope (len, max, min, etc.)
    # Global scope
    x = "global_x"
    
    def outer_function():
        # Enclosing scope
        x = "enclosing_x"
        y = "enclosing_y"
        
        def inner_function():
            # Local scope
            x = "local_x"
            z = "local_z"
            
            print(f"   Inner function:")
            print(f"     x (local): {x}")
            print(f"     y (enclosing): {y}")
            print(f"     len (built-in): {len('test')}")
            
            return x, y, z
        
        print(f"   Outer function:")
        print(f"     x (enclosing): {x}")
        print(f"     y (enclosing): {y}")
        
        return inner_function
    
    # Demonstrate LEGB
    print(f"   Global x: {x}")
    inner_func = outer_function()
    local_vars = inner_func()
    print(f"   Returned from inner: {local_vars}")
    
    # Task 4: Common scope pitfalls and solutions
    print("\nTask 4: Common scope pitfalls")
    
    def pitfall_loop_closure():
        """Demonstrate common closure pitfall with loops."""
        functions = []
        
        # Problem: All functions will reference the same variable
        for i in range(3):
            def func():
                return i  # This will always return 2 (last value of i)
            functions.append(func)
        
        return functions
    
    def fixed_loop_closure():
        """Fixed version using default parameters."""
        functions = []
        
        for i in range(3):
            def func(x=i):  # Capture current value of i
                return x
            functions.append(func)
        
        return functions
    
    def another_fix_loop_closure():
        """Another fix using nested function."""
        functions = []
        
        for i in range(3):
            def make_func(x):
                def func():
                    return x
                return func
            functions.append(make_func(i))
        
        return functions
    
    # Test pitfall and fixes
    pitfall_funcs = pitfall_loop_closure()
    fixed_funcs = fixed_loop_closure()
    another_fix_funcs = another_fix_loop_closure()
    
    print(f"   Pitfall results: {[f() for f in pitfall_funcs]}")  # [2, 2, 2]
    print(f"   Fixed results: {[f() for f in fixed_funcs]}")      # [0, 1, 2]
    print(f"   Another fix: {[f() for f in another_fix_funcs]}")  # [0, 1, 2]
    
    return counter1, account, inner_func

# Run Exercise 4
counter, bank_account, inner = exercise_4_variable_scope()
```

### Exercise 5: Advanced Function Patterns

```python
def exercise_5_advanced_patterns():
    """Exercise 5: Master advanced function patterns."""
    
    print("\n🚀 Exercise 5: Advanced Function Patterns")
    print("=" * 42)
    
    # Task 1: Higher-order functions
    print("Task 1: Higher-order functions")
    
    def apply_operation(numbers, operation):
        """Apply an operation to a list of numbers."""
        return [operation(num) for num in numbers]
    
    def create_multiplier(factor):
        """Create a multiplier function."""
        def multiply(x):
            return x * factor
        return multiply
    
    def create_validator(min_val, max_val):
        """Create a validation function."""
        def validate(value):
            return min_val <= value <= max_val
        return validate
    
    def filter_and_transform(data, filter_func, transform_func):
        """Filter data and then transform it."""
        filtered = [item for item in data if filter_func(item)]
        transformed = [transform_func(item) for item in filtered]
        return {
            "original": data,
            "filtered": filtered,
            "transformed": transformed,
            "filter_count": len(filtered),
            "transform_count": len(transformed)
        }
    
    # Test higher-order functions
    numbers = [1, 2, 3, 4, 5]
    
    # Using lambda functions
    squares = apply_operation(numbers, lambda x: x**2)
    cubes = apply_operation(numbers, lambda x: x**3)
    
    print(f"   Numbers: {numbers}")
    print(f"   Squares: {squares}")
    print(f"   Cubes: {cubes}")
    
    # Using created functions
    double = create_multiplier(2)
    triple = create_multiplier(3)
    
    doubled = apply_operation(numbers, double)
    tripled = apply_operation(numbers, triple)
    
    print(f"   Doubled: {doubled}")
    print(f"   Tripled: {tripled}")
    
    # Validation example
    age_validator = create_validator(18, 65)
    score_validator = create_validator(0, 100)
    
    ages = [16, 25, 30, 70, 45]
    scores = [85, 105, 92, -5, 78]
    
    valid_ages = [age for age in ages if age_validator(age)]
    valid_scores = [score for score in scores if score_validator(score)]
    
    print(f"   Valid ages: {valid_ages}")
    print(f"   Valid scores: {valid_scores}")
    
    # Filter and transform
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    result = filter_and_transform(
        data,
        lambda x: x % 2 == 0,  # Filter even numbers
        lambda x: x**2         # Square them
    )
    
    print(f"   Filter & transform result: {result}")
    
    # Task 2: Decorators
    print("\nTask 2: Decorators")
    
    def timing_decorator(func):
        """Decorator to measure function execution time."""
        import time
        import functools
        
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            start_time = time.time()
            result = func(*args, **kwargs)
            end_time = time.time()
            execution_time = end_time - start_time
            print(f"   ⏱️  {func.__name__} took {execution_time:.6f} seconds")
            return result
        return wrapper
    
    def caching_decorator(func):
        """Decorator to cache function results."""
        import functools
        
        cache = {}
        
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Create a cache key from arguments
            key = str(args) + str(sorted(kwargs.items()))
            
            if key in cache:
                print(f"   📋 Cache hit for {func.__name__}")
                return cache[key]
            
            result = func(*args, **kwargs)
            cache[key] = result
            print(f"   💾 Cached result for {func.__name__}")
            return result
        
        wrapper.cache = cache  # Allow access to cache
        return wrapper
    
    def retry_decorator(max_attempts=3):
        """Decorator to retry function calls on failure."""
        def decorator(func):
            import functools
            import time
            
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                for attempt in range(max_attempts):
                    try:
                        result = func(*args, **kwargs)
                        if attempt > 0:
                            print(f"   ✅ {func.__name__} succeeded on attempt {attempt + 1}")
                        return result
                    except Exception as e:
                        if attempt == max_attempts - 1:
                            print(f"   ❌ {func.__name__} failed after {max_attempts} attempts")
                            raise
                        print(f"   ⚠️  {func.__name__} failed on attempt {attempt + 1}, retrying...")
                        time.sleep(0.1)  # Brief delay before retry
            return wrapper
        return decorator
    
    # Test decorators
    @timing_decorator
    @caching_decorator
    def fibonacci(n):
        """Calculate Fibonacci number (inefficient recursive version for demo)."""
        if n <= 1:
            return n
        return fibonacci(n-1) + fibonacci(n-2)
    
    @retry_decorator(max_attempts=3)
    def unreliable_function(fail_probability=0.7):
        """Function that randomly fails to demonstrate retry decorator."""
        import random
        if random.random() < fail_probability:
            raise ValueError("Random failure occurred")
        return "Success!"
    
    # Test decorated functions
    print(f"   Fibonacci(10): {fibonacci(10)}")  # First call - slow
    print(f"   Fibonacci(10): {fibonacci(10)}")  # Second call - cached
    print(f"   Fibonacci(8): {fibonacci(8)}")    # Partially cached
    
    # Test retry decorator
    try:
        result = unreliable_function(fail_probability=0.3)
        print(f"   Unreliable function result: {result}")
    except ValueError as e:
        print(f"   Unreliable function ultimately failed: {e}")
    
    # Task 3: Function factories and closures
    print("\nTask 3: Function factories and closures")
    
    def create_calculator():
        """Create a calculator with memory."""
        memory = 0
        history = []
        
        def add(x):
            nonlocal memory
            memory += x
            history.append(f"Added {x}, result: {memory}")
            return memory
        
        def subtract(x):
            nonlocal memory
            memory -= x
            history.append(f"Subtracted {x}, result: {memory}")
            return memory
        
        def multiply(x):
            nonlocal memory
            memory *= x
            history.append(f"Multiplied by {x}, result: {memory}")
            return memory
        
        def divide(x):
            nonlocal memory
            if x != 0:
                memory /= x
                history.append(f"Divided by {x}, result: {memory}")
                return memory
            else:
                history.append("Division by zero attempted")
                return "Error: Division by zero"
        
        def clear():
            nonlocal memory
            memory = 0
            history.append("Memory cleared")
            return memory
        
        def get_memory():
            return memory
        
        def get_history():
            return history.copy()
        
        return {
            "add": add,
            "subtract": subtract,
            "multiply": multiply,
            "divide": divide,
            "clear": clear,
            "get_memory": get_memory,
            "get_history": get_history
        }
    
    def create_event_system():
        """Create an event system using closures."""
        events = {}
        
        def register_event(event_name):
            if event_name not in events:
                events[event_name] = []
        
        def subscribe(event_name, callback):
            register_event(event_name)
            events[event_name].append(callback)
        
        def unsubscribe(event_name, callback):
            if event_name in events and callback in events[event_name]:
                events[event_name].remove(callback)
        
        def emit(event_name, *args, **kwargs):
            if event_name in events:
                results = []
                for callback in events[event_name]:
                    try:
                        result = callback(*args, **kwargs)
                        results.append(result)
                    except Exception as e:
                        results.append(f"Error: {e}")
                return results
            return []
        
        def list_events():
            return {event: len(callbacks) for event, callbacks in events.items()}
        
        return {
            "subscribe": subscribe,
            "unsubscribe": unsubscribe,
            "emit": emit,
            "list_events": list_events
        }
    
    # Test function factories
    calc1 = create_calculator()
    calc2 = create_calculator()  # Independent instance
    
    print(f"   Calc1 add 10: {calc1['add'](10)}")
    print(f"   Calc1 multiply 3: {calc1['multiply'](3)}")
    print(f"   Calc2 add 5: {calc2['add'](5)}")
    print(f"   Calc1 memory: {calc1['get_memory']()}")
    print(f"   Calc2 memory: {calc2['get_memory']()}")
    
    # Event system example
    events = create_event_system()
    
    def on_user_login(username):
        return f"User {username} logged in"
    
    def on_user_login_log(username):
        return f"Logged: {username} at 2025-01-06"
    
    events["subscribe"]("user_login", on_user_login)
    events["subscribe"]("user_login", on_user_login_log)
    
    results = events["emit"]("user_login", "alice")
    print(f"   Event emission results: {results}")
    print(f"   Events summary: {events['list_events']()}")
    
    return fibonacci, calc1, events

# Run Exercise 5
fib_func, calculator, event_system = exercise_5_advanced_patterns()

---

## 🔧 Section 3: Lambda Functions and Recursion

### Exercise 6: Lambda Functions and Functional Programming

```python
def exercise_6_lambda_functions():
    """Exercise 6: Master lambda functions and functional programming."""
    
    print("\n🔧 Exercise 6: Lambda Functions")
    print("=" * 32)
    
    # Task 1: Basic lambda functions
    print("Task 1: Basic lambda functions")
    
    # Simple lambda functions
    square = lambda x: x**2
    add = lambda x, y: x + y
    is_even = lambda x: x % 2 == 0
    full_name = lambda first, last: f"{first} {last}"
    
    print(f"   Square of 5: {square(5)}")
    print(f"   Add 3 + 7: {add(3, 7)}")
    print(f"   Is 8 even: {is_even(8)}")
    print(f"   Full name: {full_name('Alice', 'Johnson')}")
    
    # Lambda with default parameters
    multiply = lambda x, y=10: x * y
    greet = lambda name, greeting="Hello": f"{greeting}, {name}!"
    
    print(f"   Multiply 5: {multiply(5)}")
    print(f"   Multiply 5*3: {multiply(5, 3)}")
    print(f"   Greet Alice: {greet('Alice')}")
    print(f"   Greet Bob: {greet('Bob', 'Hi')}")
    
    # Task 2: Lambda with built-in functions
    print("\nTask 2: Lambda with built-in functions")
    
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    words = ["python", "java", "javascript", "go", "rust", "c++"]
    people = [
        {"name": "Alice", "age": 30, "salary": 75000},
        {"name": "Bob", "age": 25, "salary": 65000},
        {"name": "Carol", "age": 35, "salary": 85000},
        {"name": "David", "age": 28, "salary": 70000}
    ]
    
    # Using map()
    squares = list(map(lambda x: x**2, numbers))
    upper_words = list(map(lambda word: word.upper(), words))
    names = list(map(lambda person: person["name"], people))
    
    print(f"   Numbers: {numbers[:5]}...")
    print(f"   Squares: {squares[:5]}...")
    print(f"   Upper words: {upper_words[:3]}...")
    print(f"   Names: {names}")
    
    # Using filter()
    even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
    long_words = list(filter(lambda word: len(word) > 4, words))
    high_earners = list(filter(lambda person: person["salary"] > 70000, people))
    
    print(f"   Even numbers: {even_numbers}")
    print(f"   Long words: {long_words}")
    print(f"   High earners: {[p['name'] for p in high_earners]}")
    
    # Using sorted()
    sorted_by_length = sorted(words, key=lambda word: len(word))
    sorted_by_age = sorted(people, key=lambda person: person["age"])
    sorted_by_salary_desc = sorted(people, key=lambda person: person["salary"], reverse=True)
    
    print(f"   Words by length: {sorted_by_length}")
    print(f"   People by age: {[p['name'] for p in sorted_by_age]}")
    print(f"   People by salary (desc): {[p['name'] for p in sorted_by_salary_desc]}")
    
    # Using reduce()
    from functools import reduce
    
    sum_numbers = reduce(lambda x, y: x + y, numbers)
    product = reduce(lambda x, y: x * y, [1, 2, 3, 4, 5])
    max_salary = reduce(lambda x, y: x if x["salary"] > y["salary"] else y, people)
    
    print(f"   Sum of numbers: {sum_numbers}")
    print(f"   Product of 1-5: {product}")
    print(f"   Highest paid: {max_salary['name']} (${max_salary['salary']})")
    
    # Task 3: Advanced lambda patterns
    print("\nTask 3: Advanced lambda patterns")
    
    # Lambda with complex logic
    grade_calculator = lambda score: (
        "A" if score >= 90 else
        "B" if score >= 80 else
        "C" if score >= 70 else
        "D" if score >= 60 else
        "F"
    )
    
    tax_calculator = lambda income: (
        income * 0.1 if income <= 20000 else
        income * 0.15 if income <= 50000 else
        income * 0.25 if income <= 100000 else
        income * 0.35
    )
    
    scores = [95, 87, 76, 62, 58, 91]
    incomes = [15000, 35000, 75000, 150000]
    
    grades = list(map(grade_calculator, scores))
    taxes = list(map(tax_calculator, incomes))
    
    print(f"   Scores: {scores}")
    print(f"   Grades: {grades}")
    print(f"   Incomes: {incomes}")
    print(f"   Taxes: {[f'${tax:.2f}' for tax in taxes]}")
    
    # Lambda in data processing pipeline
    def process_sales_data(sales_data):
        """Process sales data using lambda functions."""
        # Filter valid sales (amount > 0)
        valid_sales = list(filter(lambda sale: sale["amount"] > 0, sales_data))
        
        # Add commission (10% of amount)
        with_commission = list(map(
            lambda sale: {**sale, "commission": sale["amount"] * 0.1},
            valid_sales
        ))
        
        # Sort by amount (descending)
        sorted_sales = sorted(with_commission, 
                            key=lambda sale: sale["amount"], 
                            reverse=True)
        
        # Calculate totals
        total_amount = reduce(lambda acc, sale: acc + sale["amount"], sorted_sales, 0)
        total_commission = reduce(lambda acc, sale: acc + sale["commission"], sorted_sales, 0)
        
        return {
            "processed_sales": sorted_sales,
            "total_amount": total_amount,
            "total_commission": total_commission,
            "sale_count": len(sorted_sales)
        }
    
    sales_data = [
        {"id": 1, "product": "Laptop", "amount": 1200},
        {"id": 2, "product": "Mouse", "amount": 25},
        {"id": 3, "product": "Keyboard", "amount": 75},
        {"id": 4, "product": "Monitor", "amount": 300},
        {"id": 5, "product": "Defective", "amount": -50}  # Invalid
    ]
    
    processed = process_sales_data(sales_data)
    print(f"   Processed {processed['sale_count']} valid sales")
    print(f"   Total amount: ${processed['total_amount']}")
    print(f"   Total commission: ${processed['total_commission']:.2f}")
    print(f"   Top sale: {processed['processed_sales'][0]['product']} (${processed['processed_sales'][0]['amount']})")
    
    return square, process_sales_data, grade_calculator

# Run Exercise 6
square_func, sales_processor, grade_func = exercise_6_lambda_functions()
```

### Exercise 7: Recursion

```python
def exercise_7_recursion():
    """Exercise 7: Master recursive functions."""
    
    print("\n🔄 Exercise 7: Recursion")
    print("=" * 24)
    
    # Task 1: Basic recursion
    print("Task 1: Basic recursion")
    
    def factorial(n):
        """Calculate factorial using recursion."""
        # Base case
        if n <= 1:
            return 1
        # Recursive case
        return n * factorial(n - 1)
    
    def fibonacci(n):
        """Calculate Fibonacci number using recursion."""
        # Base cases
        if n <= 0:
            return 0
        elif n == 1:
            return 1
        # Recursive case
        return fibonacci(n - 1) + fibonacci(n - 2)
    
    def power(base, exponent):
        """Calculate power using recursion."""
        # Base case
        if exponent == 0:
            return 1
        elif exponent < 0:
            return 1 / power(base, -exponent)
        # Recursive case
        return base * power(base, exponent - 1)
    
    def sum_digits(n):
        """Sum digits of a number using recursion."""
        # Base case
        if n < 10:
            return n
        # Recursive case
        return (n % 10) + sum_digits(n // 10)
    
    # Test basic recursive functions
    print(f"   Factorial 5: {factorial(5)}")
    print(f"   Factorial 7: {factorial(7)}")
    print(f"   Fibonacci 8: {fibonacci(8)}")
    print(f"   Fibonacci 10: {fibonacci(10)}")
    print(f"   Power 2^8: {power(2, 8)}")
    print(f"   Power 3^4: {power(3, 4)}")
    print(f"   Sum digits 12345: {sum_digits(12345)}")
    print(f"   Sum digits 987: {sum_digits(987)}")
    
    # Task 2: Recursion with data structures
    print("\nTask 2: Recursion with data structures")
    
    def sum_nested_list(nested_list):
        """Sum all numbers in a nested list structure."""
        total = 0
        for item in nested_list:
            if isinstance(item, list):
                # Recursive case: item is a list
                total += sum_nested_list(item)
            elif isinstance(item, (int, float)):
                # Base case: item is a number
                total += item
        return total
    
    def flatten_list(nested_list):
        """Flatten a nested list structure."""
        result = []
        for item in nested_list:
            if isinstance(item, list):
                # Recursive case: extend with flattened sublist
                result.extend(flatten_list(item))
            else:
                # Base case: append the item
                result.append(item)
        return result
    
    def find_in_nested_dict(nested_dict, target_key):
        """Find a key in a nested dictionary structure."""
        if target_key in nested_dict:
            return nested_dict[target_key]
        
        for key, value in nested_dict.items():
            if isinstance(value, dict):
                # Recursive case: search in nested dictionary
                result = find_in_nested_dict(value, target_key)
                if result is not None:
                    return result
        
        # Base case: key not found
        return None
    
    def count_items_in_nested_structure(structure):
        """Count total items in nested structure."""
        if isinstance(structure, dict):
            count = len(structure)
            for value in structure.values():
                if isinstance(value, (dict, list)):
                    count += count_items_in_nested_structure(value)
            return count
        elif isinstance(structure, list):
            count = len(structure)
            for item in structure:
                if isinstance(item, (dict, list)):
                    count += count_items_in_nested_structure(item)
            return count
        else:
            return 1
    
    # Test with nested data structures
    nested_nums = [1, [2, 3], [4, [5, 6]], 7]
    mixed_nested = [1, [2, "hello"], [3, [4, "world"]], 5]
    
    nested_dict = {
        "level1": {
            "level2": {
                "level3": {
                    "target": "found it!",
                    "other": "data"
                },
                "other_key": "value"
            },
            "another": "value"
        },
        "top_level": "value"
    }
    
    print(f"   Nested list: {nested_nums}")
    print(f"   Sum nested: {sum_nested_list(nested_nums)}")
    print(f"   Flattened: {flatten_list(nested_nums)}")
    
    print(f"   Mixed nested: {mixed_nested}")
    print(f"   Flattened mixed: {flatten_list(mixed_nested)}")
    
    print(f"   Found target: {find_in_nested_dict(nested_dict, 'target')}")
    print(f"   Found other: {find_in_nested_dict(nested_dict, 'other')}")
    print(f"   Not found: {find_in_nested_dict(nested_dict, 'missing')}")
    
    print(f"   Items in nested dict: {count_items_in_nested_structure(nested_dict)}")
    print(f"   Items in nested list: {count_items_in_nested_structure(nested_nums)}")
    
    # Task 3: Optimized recursion (memoization)
    print("\nTask 3: Optimized recursion with memoization")
    
    def fibonacci_memoized(n, memo=None):
        """Optimized Fibonacci with memoization."""
        if memo is None:
            memo = {}
        
        if n in memo:
            return memo[n]
        
        if n <= 1:
            result = n
        else:
            result = fibonacci_memoized(n-1, memo) + fibonacci_memoized(n-2, memo)
        
        memo[n] = result
        return result
    
    def count_paths(m, n, memo=None):
        """Count paths in m x n grid (only right and down moves)."""
        if memo is None:
            memo = {}
        
        # Create a key for memoization
        key = (m, n)
        if key in memo:
            return memo[key]
        
        # Base cases
        if m == 1 or n == 1:
            result = 1
        else:
            # Recursive case: paths from top + paths from left
            result = count_paths(m-1, n, memo) + count_paths(m, n-1, memo)
        
        memo[key] = result
        return result
    
    def longest_common_subsequence(str1, str2, memo=None):
        """Find length of longest common subsequence."""
        if memo is None:
            memo = {}
        
        key = (str1, str2)
        if key in memo:
            return memo[key]
        
        # Base cases
        if not str1 or not str2:
            result = 0
        elif str1[0] == str2[0]:
            # Characters match
            result = 1 + longest_common_subsequence(str1[1:], str2[1:], memo)
        else:
            # Characters don't match, try both possibilities
            result = max(
                longest_common_subsequence(str1[1:], str2, memo),
                longest_common_subsequence(str1, str2[1:], memo)
            )
        
        memo[key] = result
        return result
    
    # Test optimized recursive functions
    import time
    
    # Compare regular vs memoized Fibonacci
    start_time = time.time()
    fib_regular = fibonacci(30)
    regular_time = time.time() - start_time
    
    start_time = time.time()
    fib_memoized = fibonacci_memoized(30)
    memoized_time = time.time() - start_time
    
    print(f"   Fibonacci(30) regular: {fib_regular} in {regular_time:.6f}s")
    print(f"   Fibonacci(30) memoized: {fib_memoized} in {memoized_time:.6f}s")
    print(f"   Speedup: {regular_time/memoized_time:.1f}x faster")
    
    # Test other optimized functions
    paths_3x3 = count_paths(3, 3)
    paths_5x4 = count_paths(5, 4)
    
    print(f"   Paths in 3x3 grid: {paths_3x3}")
    print(f"   Paths in 5x4 grid: {paths_5x4}")
    
    lcs_length = longest_common_subsequence("ABCDGH", "AEDFHR")
    print(f"   LCS length: {lcs_length}")
    
    # Task 4: Tail recursion and limits
    print("\nTask 4: Tail recursion and recursion limits")
    
    def factorial_tail_recursive(n, accumulator=1):
        """Tail-recursive factorial (Python doesn't optimize this)."""
        if n <= 1:
            return accumulator
        return factorial_tail_recursive(n - 1, accumulator * n)
    
    def sum_range_tail_recursive(start, end, accumulator=0):
        """Tail-recursive sum of range."""
        if start > end:
            return accumulator
        return sum_range_tail_recursive(start + 1, end, accumulator + start)
    
    # Check recursion limit
    import sys
    print(f"   Current recursion limit: {sys.getrecursionlimit()}")
    
    # Test tail recursive functions
    print(f"   Factorial 10 (tail): {factorial_tail_recursive(10)}")
    print(f"   Sum 1-100 (tail): {sum_range_tail_recursive(1, 100)}")
    
    # Demonstrate recursion limit (be careful!)
    try:
        # This would cause a recursion limit error
        # factorial(5000)  # Don't actually run this!
        print("   Note: Regular recursion has limits (max ~1000 calls)")
    except RecursionError:
        print("   RecursionError: Maximum recursion depth exceeded")
    
    return fibonacci_memoized, count_paths, flatten_list

# Run Exercise 7
fib_memo, paths_func, flatten_func = exercise_7_recursion()

---

## ✅ Verification Tests

Run the following tests to verify your mastery of Python functions:

### Test 1: Comprehensive Function Test

**Type**: Unit Test | **Points**: 25

```python
"""
Comprehensive test suite for Python functions
Tests all concepts: definition, parameters, scope, advanced patterns
"""

import unittest
import time
import sys
from functools import wraps
from unittest.mock import patch
import io

class TestFunctions(unittest.TestCase):
    """Test cases for Python function concepts."""
    
    def test_basic_function_definition(self):
        """Test basic function definition and calling."""
        print("\n🧪 Testing Basic Function Definition...")
        
        def simple_function():
            return "Hello, World!"
        
        def function_with_params(x, y):
            return x + y
        
        def function_with_default(x, y=10):
            return x * y
        
        # Test function calls
        self.assertEqual(simple_function(), "Hello, World!")
        self.assertEqual(function_with_params(3, 5), 8)
        self.assertEqual(function_with_default(7), 70)
        self.assertEqual(function_with_default(7, 3), 21)
        
        # Test function attributes
        self.assertEqual(simple_function.__name__, "simple_function")
        self.assertTrue(callable(simple_function))
        
        print("   ✅ Basic function definition test passed!")
    
    def test_parameter_types(self):
        """Test different parameter types."""
        print("\n🧪 Testing Parameter Types...")
        
        def complex_function(required, default=10, *args, keyword_only, **kwargs):
            return {
                "required": required,
                "default": default,
                "args": args,
                "keyword_only": keyword_only,
                "kwargs": kwargs
            }
        
        result = complex_function(
            "req_val", 
            "custom_default",
            "arg1", "arg2",
            keyword_only="kw_val",
            extra1="extra1_val",
            extra2="extra2_val"
        )
        
        expected = {
            "required": "req_val",
            "default": "custom_default", 
            "args": ("arg1", "arg2"),
            "keyword_only": "kw_val",
            "kwargs": {"extra1": "extra1_val", "extra2": "extra2_val"}
        }
        
        self.assertEqual(result, expected)
        
        print("   ✅ Parameter types test passed!")
    
    def test_variable_arguments(self):
        """Test *args and **kwargs functionality."""
        print("\n🧪 Testing Variable Arguments...")
        
        def sum_all(*numbers):
            return sum(numbers) if numbers else 0
        
        def build_profile(**info):
            return {k: v for k, v in info.items()}
        
        def flexible_function(*args, **kwargs):
            return len(args), len(kwargs)
        
        # Test *args
        self.assertEqual(sum_all(), 0)
        self.assertEqual(sum_all(1, 2, 3, 4, 5), 15)
        
        # Test **kwargs
        profile = build_profile(name="Alice", age=30, city="New York")
        self.assertEqual(profile["name"], "Alice")
        self.assertEqual(len(profile), 3)
        
        # Test combination
        args_len, kwargs_len = flexible_function(1, 2, 3, a=1, b=2)
        self.assertEqual(args_len, 3)
        self.assertEqual(kwargs_len, 2)
        
        print("   ✅ Variable arguments test passed!")
    
    def test_scope_and_closures(self):
        """Test variable scope and closures."""
        print("\n🧪 Testing Scope and Closures...")
        
        global_var = "global"
        
        def outer_function(x):
            outer_var = "outer"
            
            def inner_function(y):
                inner_var = "inner"
                return f"{global_var}-{outer_var}-{inner_var}-{x}-{y}"
            
            return inner_function
        
        def create_counter(start=0):
            count = start
            
            def increment():
                nonlocal count
                count += 1
                return count
            
            def get_count():
                return count
            
            return increment, get_count
        
        # Test closure
        closure_func = outer_function("param")
        result = closure_func("arg")
        self.assertEqual(result, "global-outer-inner-param-arg")
        
        # Test nonlocal
        inc, get = create_counter(5)
        self.assertEqual(get(), 5)
        self.assertEqual(inc(), 6)
        self.assertEqual(inc(), 7)
        self.assertEqual(get(), 7)
        
        print("   ✅ Scope and closures test passed!")
    
    def test_higher_order_functions(self):
        """Test higher-order functions and decorators."""
        print("\n🧪 Testing Higher-Order Functions...")
        
        def apply_twice(func, value):
            return func(func(value))
        
        def create_multiplier(factor):
            return lambda x: x * factor
        
        def simple_decorator(func):
            @wraps(func)
            def wrapper(*args, **kwargs):
                result = func(*args, **kwargs)
                return f"Decorated: {result}"
            return wrapper
        
        # Test higher-order function
        double = create_multiplier(2)
        result = apply_twice(double, 5)  # (5 * 2) * 2 = 20
        self.assertEqual(result, 20)
        
        # Test decorator
        @simple_decorator
        def greet(name):
            return f"Hello, {name}!"
        
        decorated_result = greet("Alice")
        self.assertEqual(decorated_result, "Decorated: Hello, Alice!")
        
        print("   ✅ Higher-order functions test passed!")
    
    def test_lambda_functions(self):
        """Test lambda functions and functional programming."""
        print("\n🧪 Testing Lambda Functions...")
        
        # Basic lambda tests
        square = lambda x: x**2
        add = lambda x, y: x + y
        
        self.assertEqual(square(5), 25)
        self.assertEqual(add(3, 7), 10)
        
        # Lambda with built-in functions
        numbers = [1, 2, 3, 4, 5]
        
        squares = list(map(lambda x: x**2, numbers))
        evens = list(filter(lambda x: x % 2 == 0, numbers))
        sorted_desc = sorted(numbers, key=lambda x: -x)
        
        self.assertEqual(squares, [1, 4, 9, 16, 25])
        self.assertEqual(evens, [2, 4])
        self.assertEqual(sorted_desc, [5, 4, 3, 2, 1])
        
        print("   ✅ Lambda functions test passed!")
    
    def test_recursion(self):
        """Test recursive functions."""
        print("\n🧪 Testing Recursion...")
        
        def factorial(n):
            if n <= 1:
                return 1
            return n * factorial(n - 1)
        
        def fibonacci(n):
            if n <= 1:
                return n
            return fibonacci(n - 1) + fibonacci(n - 2)
        
        def sum_list(lst):
            if not lst:
                return 0
            return lst[0] + sum_list(lst[1:])
        
        # Test factorial
        self.assertEqual(factorial(5), 120)
        self.assertEqual(factorial(0), 1)
        
        # Test fibonacci
        self.assertEqual(fibonacci(6), 8)
        self.assertEqual(fibonacci(0), 0)
        self.assertEqual(fibonacci(1), 1)
        
        # Test list recursion
        self.assertEqual(sum_list([1, 2, 3, 4, 5]), 15)
        self.assertEqual(sum_list([]), 0)
        
        print("   ✅ Recursion test passed!")

def practical_function_test():
    """Test practical function applications."""
    print("\n🧪 Practical Function Applications Test")
    print("=" * 44)
    
    def create_data_processor():
        """Create a data processing system using various function concepts."""
        
        # Closure for maintaining state
        processed_count = 0
        error_count = 0
        
        def validate_data(data):
            """Validate input data."""
            if not isinstance(data, dict):
                return False, "Data must be a dictionary"
            if "id" not in data or "value" not in data:
                return False, "Data must have 'id' and 'value' fields"
            return True, "Valid"
        
        def transform_data(data, *transformations, **options):
            """Apply transformations to data."""
            result = data.copy()
            
            for transform in transformations:
                result = transform(result)
            
            if options.get("add_timestamp", False):
                result["timestamp"] = "2025-01-06T10:00:00"
            
            if options.get("add_metadata", False):
                result["metadata"] = {"processed": True}
            
            return result
        
        def process(data, *transformations, **options):
            """Main processing function."""
            nonlocal processed_count, error_count
            
            # Validate
            is_valid, message = validate_data(data)
            if not is_valid:
                error_count += 1
                return {"error": message, "original": data}
            
            # Transform
            try:
                result = transform_data(data, *transformations, **options)
                processed_count += 1
                return {"success": True, "data": result}
            except Exception as e:
                error_count += 1
                return {"error": str(e), "original": data}
        
        def get_stats():
            """Get processing statistics."""
            return {
                "processed": processed_count,
                "errors": error_count,
                "total": processed_count + error_count
            }
        
        return process, get_stats
    
    # Test the data processor
    processor, get_stats = create_data_processor()
    
    # Define some transformations
    add_prefix = lambda data: {**data, "id": f"PREFIX_{data['id']}"}
    double_value = lambda data: {**data, "value": data["value"] * 2}
    add_category = lambda data: {**data, "category": "processed"}
    
    # Test data
    test_data = [
        {"id": "001", "value": 10},
        {"id": "002", "value": 20},
        {"invalid": "data"},  # Should cause error
        {"id": "003", "value": 30}
    ]
    
    print("   Processing test data...")
    results = []
    
    for data in test_data:
        result = processor(
            data,
            add_prefix,
            double_value,
            add_category,
            add_timestamp=True,
            add_metadata=True
        )
        results.append(result)
    
    # Verify results
    successful_results = [r for r in results if "success" in r]
    error_results = [r for r in results if "error" in r]
    
    print(f"   Successful processing: {len(successful_results)}")
    print(f"   Errors: {len(error_results)}")
    
    # Check a successful result
    if successful_results:
        sample = successful_results[0]["data"]
        assert sample["id"].startswith("PREFIX_")
        assert sample["value"] == 20  # Original 10 * 2
        assert sample["category"] == "processed"
        assert "timestamp" in sample
        assert "metadata" in sample
    
    stats = get_stats()
    print(f"   Final stats: {stats}")
    
    # Verify statistics
    assert stats["processed"] == 3
    assert stats["errors"] == 1
    assert stats["total"] == 4
    
    print("   ✅ Practical function test passed!")
    return True

def comprehensive_function_test():
    """Run all function tests."""
    print("🧪 Comprehensive Function Tests")
    print("=" * 35)
    
    # Run unittest cases
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestFunctions)
    
    runner = unittest.TextTestRunner(verbosity=0)
    result = runner.run(suite)
    
    # Run practical tests
    practical_success = practical_function_test()
    
    print("\n📊 Test Results:")
    print(f"   Unit tests run: {result.testsRun}")
    print(f"   Failures: {len(result.failures)}")
    print(f"   Errors: {len(result.errors)}")
    print(f"   Practical tests: {'✅ Passed' if practical_success else '❌ Failed'}")
    
    if result.wasSuccessful() and practical_success:
        print("\n🎉 All function tests passed!")
        print("You have mastered Python functions!")
        return True
    else:
        print("\n❌ Some tests failed. Review the concepts and try again.")
        if result.failures:
            print("Failures:")
            for test, traceback in result.failures:
                print(f"  - {test}")
        if result.errors:
            print("Errors:")
            for test, traceback in result.errors:
                print(f"  - {test}")
        return False

if __name__ == "__main__":
    comprehensive_function_test()
```

---

## 🏆 Challenge

### Challenge: Advanced Function Framework

**Objective**: Build a comprehensive function framework that demonstrates mastery of all function concepts in Python.

**Requirements**:

Create a Python program called `function_framework.py` that implements a complete function management and execution system with the following components:

#### 1. Function Registry and Management System

```python
# Required implementation structure:
class FunctionFramework:
    def __init__(self):
        # Function registry with metadata
        self.functions = {}
        self.execution_history = []
        self.performance_stats = {}
        
        # Decorator registry
        self.decorators = {}
        
        # Plugin system for extensions
        self.plugins = {}
```

#### 2. Core Features to Implement

**Feature 1: Dynamic Function Registration**
- Register functions with metadata (name, description, parameters, return type)
- Support for all parameter types (*args, **kwargs, keyword-only, defaults)
- Function validation and type checking
- Category-based organization

**Feature 2: Advanced Decorator System**
- Built-in decorators: @timer, @cache, @retry, @validate, @log
- Custom decorator registration and composition
- Decorator chain optimization
- Performance monitoring for decorated functions

**Feature 3: Function Execution Engine**
- Safe function execution with error handling
- Parameter validation and type conversion
- Execution history and audit trail
- Performance profiling and optimization suggestions

**Feature 4: Plugin Architecture**
- Dynamic plugin loading and registration
- Plugin dependency management
- Hook system for extending functionality
- Plugin configuration and settings

**Feature 5: Function Analytics and Optimization**
- Performance metrics collection
- Memory usage tracking
- Execution pattern analysis
- Optimization recommendations

#### 3. Technical Requirements

**Function Concepts to Demonstrate:**
- **Basic Functions**: Definition, calling, return values
- **Parameter Mastery**: All parameter types with validation
- **Scope Management**: Local, global, nonlocal with proper handling
- **Closures**: State management and factory patterns
- **Decorators**: Custom decorators with proper wrapping
- **Higher-Order Functions**: Functions as first-class objects
- **Lambda Functions**: Functional programming patterns
- **Recursion**: With optimization and memoization

**Advanced Requirements:**
- Type hints throughout the codebase
- Comprehensive error handling and logging
- Thread-safe function execution
- Memory-efficient implementations
- Extensive documentation and examples

#### 4. Sample Implementation Framework

```python
from typing import Callable, Dict, List, Any, Optional, Union
from functools import wraps, lru_cache
import time
import inspect
import logging
from dataclasses import dataclass
from enum import Enum
import threading

class ParameterType(Enum):
    """Parameter type enumeration."""
    POSITIONAL = "positional"
    KEYWORD = "keyword"
    VAR_POSITIONAL = "var_positional"  # *args
    VAR_KEYWORD = "var_keyword"        # **kwargs
    KEYWORD_ONLY = "keyword_only"

@dataclass
class FunctionMetadata:
    """Metadata for registered functions."""
    name: str
    description: str
    parameters: Dict[str, ParameterType]
    return_type: type
    category: str
    created_at: str
    author: str

class FunctionFramework:
    """Advanced function management framework."""
    
    def __init__(self):
        # Your implementation here
        pass
    
    def register_function(self, func: Callable, metadata: FunctionMetadata) -> bool:
        """Register a function with metadata."""
        # Implementation required
        pass
    
    def create_decorator(self, name: str, decorator_func: Callable) -> Callable:
        """Register a custom decorator."""
        # Implementation required
        pass
    
    def execute_function(self, name: str, *args, **kwargs) -> Dict[str, Any]:
        """Execute a registered function safely."""
        # Implementation required
        pass
    
    def get_performance_report(self, function_name: Optional[str] = None) -> Dict[str, Any]:
        """Generate performance report."""
        # Implementation required
        pass
    
    def optimize_function(self, function_name: str) -> Dict[str, Any]:
        """Provide optimization suggestions."""
        # Implementation required
        pass

# Your challenge: Implement all methods and demonstrate usage
```

#### 5. Required Demonstrations

Create comprehensive demonstrations that show:

1. **Function Registration System**:
   ```python
   # Register various function types
   framework.register_function(
       lambda x, y=10: x * y,
       FunctionMetadata(
           name="multiplier",
           description="Multiply two numbers",
           parameters={"x": ParameterType.POSITIONAL, "y": ParameterType.KEYWORD},
           return_type=int,
           category="math",
           created_at="2025-01-06",
           author="student"
       )
   )
   ```

2. **Custom Decorator Creation**:
   ```python
   # Create and register custom decorators
   @framework.create_decorator("benchmark")
   def benchmark_decorator(func):
       # Implementation that measures performance
       pass
   ```

3. **Advanced Function Execution**:
   ```python
   # Execute with validation and monitoring
   result = framework.execute_function(
       "complex_calculation",
       data=[1, 2, 3, 4, 5],
       algorithm="optimized",
       cache=True
   )
   ```

#### 6. Bonus Features (Extra Credit)

- **Async Function Support**: Handle async/await functions
- **Distributed Execution**: Execute functions across multiple processes
- **Function Versioning**: Manage different versions of functions
- **API Generation**: Auto-generate REST API endpoints from functions
- **Code Generation**: Generate optimized C extensions for hot functions
- **Machine Learning Integration**: Use ML to optimize function parameters

#### 7. Testing Requirements

Create comprehensive tests that verify:
- Function registration and metadata handling
- All parameter types and validation
- Decorator composition and execution
- Error handling and recovery
- Performance monitoring accuracy
- Thread safety under concurrent access
- Memory management and leak detection

**Success Criteria:**
- All function concepts implemented correctly
- Robust error handling and validation
- Performance targets met (sub-millisecond function calls)
- Comprehensive documentation with examples
- Real-world use cases demonstrated
- Thread-safe and memory-efficient implementation

---

## 💡 Tips and Best Practices

### 🎯 Function Design Principles

**1. Single Responsibility Principle:**
```python
# Good: Function does one thing well
def calculate_tax(income, tax_rate):
    """Calculate tax for given income and rate."""
    return income * tax_rate

def format_currency(amount):
    """Format amount as currency string."""
    return f"${amount:.2f}"

# Avoid: Function doing multiple unrelated things
def calculate_and_format_tax(income, tax_rate):
    """This function does too much."""
    tax = income * tax_rate
    formatted = f"${tax:.2f}"
    print(f"Tax calculated: {formatted}")
    return tax, formatted
```

**2. Pure Functions When Possible:**
```python
# Good: Pure function (no side effects, same input = same output)
def add_numbers(a, b):
    """Pure function - predictable and testable."""
    return a + b

# Avoid: Functions with side effects when not necessary
global_counter = 0
def impure_add(a, b):
    """Impure function - has side effects."""
    global global_counter
    global_counter += 1  # Side effect
    print(f"Called {global_counter} times")  # Side effect
    return a + b
```

### 🔧 Parameter Design Best Practices

**1. Parameter Ordering:**
```python
# Good: Logical parameter order
def create_user(name, email, age=None, active=True, **preferences):
    """Required first, then optional, then *args/**kwargs."""
    pass

# Avoid: Confusing parameter order
def create_user(active=True, name, **preferences, age=None, email):
    """This won't even work due to syntax errors."""
    pass
```

**2. Default Parameter Pitfalls:**
```python
# Problem: Mutable default arguments
def add_item(item, target_list=[]):  # DON'T DO THIS
    target_list.append(item)
    return target_list

# Solution: Use None and create new objects
def add_item(item, target_list=None):
    if target_list is None:
        target_list = []
    target_list.append(item)
    return target_list

# Alternative: Use immutable defaults
def add_item(item, target_list=None):
    target_list = target_list or []
    target_list.append(item)
    return target_list
```

**3. Type Hints and Validation:**
```python
from typing import List, Dict, Optional, Union

def process_data(
    data: List[Dict[str, Union[str, int]]],
    filters: Optional[Dict[str, str]] = None,
    limit: int = 100
) -> List[Dict[str, Union[str, int]]]:
    """
    Process data with optional filters and limit.
    
    Args:
        data: List of dictionaries containing the data
        filters: Optional filters to apply
        limit: Maximum number of results to return
        
    Returns:
        Processed and filtered data
        
    Raises:
        ValueError: If data is empty or invalid
        TypeError: If data format is incorrect
    """
    if not data:
        raise ValueError("Data cannot be empty")
    
    # Implementation here
    pass
```

### ⚡ Performance Optimization

**1. Function Call Overhead:**
```python
# For simple operations, sometimes built-ins are faster
numbers = list(range(1000000))

# Slower: Custom function call overhead
def square(x):
    return x * x
result = [square(x) for x in numbers]

# Faster: Lambda or inline operation
result = [x * x for x in numbers]

# Fastest: Built-in when applicable
import operator
result = list(map(operator.mul, numbers, numbers))
```

**2. Caching and Memoization:**
```python
from functools import lru_cache

# Expensive function with caching
@lru_cache(maxsize=128)
def expensive_calculation(n):
    """Cache results for repeated calls."""
    # Simulate expensive operation
    time.sleep(0.1)
    return n ** 2

# Custom caching for more control
def cached_function(cache_size=100):
    cache = {}
    
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            key = str(args) + str(sorted(kwargs.items()))
            
            if key in cache:
                return cache[key]
            
            result = func(*args, **kwargs)
            
            if len(cache) >= cache_size:
                # Remove oldest entry (simple FIFO)
                oldest_key = next(iter(cache))
                del cache[oldest_key]
            
            cache[key] = result
            return result
        
        wrapper.cache = cache  # Allow cache inspection
        return wrapper
    return decorator
```

### 🧠 Memory Management

**1. Generator Functions for Large Data:**
```python
# Memory-efficient: Use generators for large datasets
def read_large_file(filename):
    """Generator that yields lines one at a time."""
    with open(filename, 'r') as file:
        for line in file:
            yield line.strip()

# Memory-efficient: Generator expressions
def process_large_dataset(data):
    """Process data without loading everything into memory."""
    return (transform(item) for item in data if is_valid(item))

# Avoid: Loading everything into memory
def read_large_file_bad(filename):
    """This loads entire file into memory."""
    with open(filename, 'r') as file:
        return [line.strip() for line in file]  # Memory intensive
```

**2. Closure Memory Management:**
```python
# Be careful with closure memory usage
def create_processor(large_data):
    """Closure that might retain large_data unnecessarily."""
    
    # Good: Only keep what you need
    data_summary = summarize(large_data)
    
    def process(item):
        # Use summary instead of full large_data
        return process_with_summary(item, data_summary)
    
    return process

# Avoid: Keeping unnecessary references
def create_processor_bad(large_data):
    def process(item):
        # This keeps large_data in memory even if not needed
        return simple_process(item)  # Doesn't use large_data
    
    return process
```

### 🐛 Debugging and Testing

**1. Function Debugging Strategies:**
```python
import logging
import functools

def debug_function(func):
    """Decorator for debugging function calls."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Log function entry
        logging.debug(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")
        
        try:
            result = func(*args, **kwargs)
            logging.debug(f"{func.__name__} returned {result}")
            return result
        except Exception as e:
            logging.error(f"{func.__name__} raised {type(e).__name__}: {e}")
            raise
    
    return wrapper

def trace_calls(func):
    """Trace function calls for debugging."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        indent = "  " * wrapper.call_depth
        print(f"{indent}→ {func.__name__}({args}, {kwargs})")
        
        wrapper.call_depth += 1
        try:
            result = func(*args, **kwargs)
            wrapper.call_depth -= 1
            print(f"{indent}← {func.__name__} = {result}")
            return result
        except Exception as e:
            wrapper.call_depth -= 1
            print(f"{indent}← {func.__name__} raised {e}")
            raise
    
    wrapper.call_depth = 0
    return wrapper
```

**2. Testing Functions:**
```python
import unittest
from unittest.mock import patch, MagicMock

class TestMyFunctions(unittest.TestCase):
    """Test cases for custom functions."""
    
    def test_function_with_external_dependency(self):
        """Test function that depends on external service."""
        
        def fetch_user_data(user_id):
            # This function calls external API
            response = external_api.get_user(user_id)
            return response.json()
        
        # Mock the external dependency
        with patch('external_api.get_user') as mock_get:
            mock_response = MagicMock()
            mock_response.json.return_value = {"id": 123, "name": "Alice"}
            mock_get.return_value = mock_response
            
            result = fetch_user_data(123)
            
            self.assertEqual(result["name"], "Alice")
            mock_get.assert_called_once_with(123)
    
    def test_recursive_function(self):
        """Test recursive function with edge cases."""
        
        def factorial(n):
            if n <= 1:
                return 1
            return n * factorial(n - 1)
        
        # Test normal cases
        self.assertEqual(factorial(5), 120)
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(1), 1)
        
        # Test edge cases
        with self.assertRaises(RecursionError):
            factorial(-1)  # Should cause infinite recursion
```

### 🔒 Security Considerations

**1. Input Validation:**
```python
def secure_function(user_input: str, max_length: int = 100) -> str:
    """Secure function with input validation."""
    
    # Validate input type
    if not isinstance(user_input, str):
        raise TypeError("Input must be a string")
    
    # Validate input length
    if len(user_input) > max_length:
        raise ValueError(f"Input too long (max {max_length} characters)")
    
    # Sanitize input
    sanitized = user_input.strip()
    
    # Remove potentially dangerous characters
    dangerous_chars = ["<", ">", "&", "\"", "'"]
    for char in dangerous_chars:
        sanitized = sanitized.replace(char, "")
    
    return sanitized

def validate_numeric_input(value, min_val=None, max_val=None):
    """Validate numeric input with bounds checking."""
    try:
        num_value = float(value)
    except (ValueError, TypeError):
        raise ValueError("Input must be a valid number")
    
    if min_val is not None and num_value < min_val:
        raise ValueError(f"Value must be at least {min_val}")
    
    if max_val is not None and num_value > max_val:
        raise ValueError(f"Value must be at most {max_val}")
    
    return num_value
```

---

**🎉 Congratulations!** You have mastered Python functions completely! You now understand how to create modular, reusable, and efficient code using all aspects of Python's function system.

---

*Next Lab: [Lab 06 - Object-Oriented Programming (OOP)](lab_06_Object-Oriented_Programming_O.md)*
```
```
```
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

### Exercise 1: Hands-on: Functions: Defining, calling, arguments, *args, **kwargs, scope

**Description**: Practical implementation of functions: defining, calling, arguments, *args, **kwargs, scope

**Time Estimate**: 15-30 minutes

**Steps**:
1. Define functions with different parameter types
2. Implement functions with *args and **kwargs
3. Create nested functions and closures
4. Write lambda functions for simple operations
5. Test function scope and variable accessibility

**Expected Outcome**: Working implementation demonstrating functions: defining, calling, arguments, *args, **kwargs, scope

---

## 💻 Code Examples

### Functions: Defining, calling, arguments, *args, **kwargs, scope

```python
# Function Examples

def greet(name, greeting="Hello"):
    """Simple greeting function with default parameter"""
    return f"{greeting}, {name}!"

def calculate_stats(*numbers):
    """Function with *args to handle variable number of arguments"""
    if not numbers:
        return {"count": 0, "sum": 0, "average": 0}
    
    return {
        "count": len(numbers),
        "sum": sum(numbers),
        "average": sum(numbers) / len(numbers),
        "min": min(numbers),
        "max": max(numbers)
    }

def process_data(**kwargs):
    """Function with **kwargs for named parameters"""
    result = []
    for key, value in kwargs.items():
        result.append(f"{key}: {value}")
    return "\n".join(result)

# Test functions
print(greet("AI Developer"))
print(greet("ML Engineer", "Hi"))

stats = calculate_stats(10, 20, 30, 40, 50)
print("Statistics:", stats)

info = process_data(name="AI Lab", version="1.1", status="active")
print("\nProcessed Data:")
print(info)

# Lambda function
square = lambda x: x ** 2
numbers = [1, 2, 3, 4, 5]
squared = list(map(square, numbers))
print(f"\nOriginal: {numbers}")
print(f"Squared: {squared}")
                    
```

---

## ✅ Verification Tests

Run the following tests to verify your implementation:

### Test 1: Verify Functions: Defining, calling, arguments, *args, **kwargs, scope Implementation

**Type**: unit_test | **Points**: 10

```python
import unittest

class TestFunctionsDefining,calling,arguments,*args,**kwargs,scope(unittest.TestCase):
    
    def test_basic_functionality(self):
        """Test basic functionality of Functions: Defining, calling, arguments, *args, **kwargs, scope"""
        # Add your test implementation here
        self.assertTrue(True, "Basic functionality test")
    
    def test_edge_cases(self):
        """Test edge cases for Functions: Defining, calling, arguments, *args, **kwargs, scope"""
        # Add edge case tests here
        self.assertTrue(True, "Edge cases test")
    
    def test_error_handling(self):
        """Test error handling for Functions: Defining, calling, arguments, *args, **kwargs, scope"""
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

**Question**: Which of the following best describes Functions: Defining, calling, arguments, *args, **kwargs, scope?

- A fundamental concept in Functions: Defining, calling, arguments, *args, **kwargs, scope
- An advanced technique in Functions: Defining, calling, arguments, *args, **kwargs, scope
- A tool used for Functions: Defining, calling, arguments, *args, **kwargs, scope
- A framework for Functions: Defining, calling, arguments, *args, **kwargs, scope

**Correct Answer**: A
**Explanation**: Explanation about Functions: Defining, calling, arguments, *args, **kwargs, scope fundamentals

### Question 2 (15 points)

**Type**: practical

**Question**: Implement a simple example demonstrating Functions: Defining, calling, arguments, *args, **kwargs, scope

**Requirements**:
- Use appropriate syntax for Functions: Defining, calling, arguments, *args, **kwargs, scope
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

*Happy coding! 🚀*
