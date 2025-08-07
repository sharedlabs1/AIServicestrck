# Lab 09: Error Handling and Exception Management - Robust Python Applications

## 📋 Lab Information

- **Module**: Python Core Programming
- **Lab Number**: 9
- **Difficulty Level**: Intermediate
- **Estimated Time**: 3-4 hours
- **Created**: 2025-08-06
- **Enhanced**: Comprehensive error handling curriculum with real-world patterns and best practices

---

## 🎯 Learning Objectives

By the end of this lab, you will be able to:

1. **Master Exception Handling**: Implement robust try-except-finally blocks with proper exception hierarchy
2. **Create Custom Exceptions**: Design and implement custom exception classes for specific business logic
3. **Handle Error Propagation**: Understand exception propagation and implement appropriate error boundaries
4. **Implement Logging Systems**: Integrate comprehensive logging for error tracking and debugging
5. **Apply Defensive Programming**: Write defensive code that gracefully handles unexpected conditions
6. **Design Error Recovery**: Implement retry mechanisms and graceful degradation strategies
7. **Debug Complex Issues**: Use advanced debugging techniques and error analysis tools
8. **Build Resilient Systems**: Create fault-tolerant applications with proper error handling architecture

---

## 📚 Prerequisites

- **Required Knowledge**: 
  - Python basic syntax and variables (Lab 02)
  - Control flow structures (Lab 03)
  - Data structures (Lab 04)
  - Functions and scope (Lab 05)
  - Object-oriented programming (Lab 06)
  - Modules and packages (Lab 07)
- **Technical Setup**: Python 3.8+, text editor or IDE
- **Recommended Reading**: Python Exception Handling documentation and debugging guides

---

## 🔧 Environment Setup

### System Requirements
- **Python Version**: 3.8+ (for enhanced error handling features)
- **Memory**: 8GB RAM recommended
- **Disk Space**: 10GB free space (for logging and debugging examples)
- **OS**: Windows 10+, macOS 10.15+, Ubuntu 18.04+

### Installation Steps

#### Step 1: Python Environment Setup

```bash
# Verify Python installation and version
python --version

# Create dedicated virtual environment for error handling lab
python -m venv error_handling_lab_env

# Activate virtual environment
# Windows:
error_handling_lab_env\Scripts\activate
# macOS/Linux:
source error_handling_lab_env/bin/activate

# Verify activation
which python  # Should point to virtual environment
```

#### Step 2: Install Development and Debugging Dependencies

```bash
# Update pip to latest version
python -m pip install --upgrade pip

# Install debugging and profiling tools
pip install pdb-attach ipdb pudb
pip install memory_profiler line_profiler

# Install testing and quality tools
pip install pytest pytest-cov pytest-mock
pip install black flake8 mypy bandit

# Install logging and monitoring tools
pip install structlog colorlog
pip install rich  # For beautiful terminal output

# Install network and data handling libraries (for examples)
pip install requests aiohttp
pip install sqlalchemy pandas

# Install development tools
pip install jupyter notebook ipython
```

#### Step 3: Create Lab Directory Structure

```bash
# Create comprehensive directory structure for error handling lab
mkdir -p lab09_error_handling/{
    basic_exceptions,
    custom_exceptions,
    error_recovery,
    logging_systems,
    debugging_tools,
    resilient_applications,
    enterprise_patterns
}

# Navigate to lab directory
cd lab09_error_handling
```

---

## 🚀 Lab Exercises

### Exercise 1: Mastering Basic Exception Handling

**Objective**: Understand fundamental exception handling mechanisms and built-in exception types
**Time Estimate**: 45 minutes
**Difficulty**: Beginner to Intermediate

#### Part A: Exception Hierarchy and Basic Handling

Create a comprehensive demonstration of Python's exception system:

```python
# File: basic_exceptions/exception_fundamentals.py
"""
Comprehensive demonstration of Python's exception handling fundamentals.

This module explores the exception hierarchy, basic exception handling patterns,
and best practices for robust error management.

Author: Student Name
Date: 2025-08-06
Version: 1.0
"""

import sys
import traceback
import logging
from typing import Any, Optional, Dict, List, Union
from pathlib import Path

# Configure basic logging for demonstrations
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class ExceptionDemonstrator:
    """
    Demonstrates various exception handling patterns and techniques.
    """
    
    def __init__(self):
        """Initialize the exception demonstrator."""
        self.error_log = []
        self.success_count = 0
        self.error_count = 0
    
    def demonstrate_basic_exceptions(self):
        """Demonstrate common built-in exceptions and their handling."""
        print("=== Basic Exception Handling Demonstration ===\n")
        
        # Dictionary of exception demonstrations
        demonstrations = {
            "ZeroDivisionError": self._demo_zero_division,
            "TypeError": self._demo_type_error,
            "ValueError": self._demo_value_error,
            "IndexError": self._demo_index_error,
            "KeyError": self._demo_key_error,
            "FileNotFoundError": self._demo_file_not_found,
            "AttributeError": self._demo_attribute_error,
            "ImportError": self._demo_import_error
        }
        
        for exception_name, demo_func in demonstrations.items():
            print(f"--- {exception_name} Demonstration ---")
            try:
                demo_func()
                self.success_count += 1
            except Exception as e:
                self.error_count += 1
                self.error_log.append(f"{exception_name}: {str(e)}")
                print(f"Unexpected error in {exception_name} demo: {e}")
            print()
    
    def _demo_zero_division(self):
        """Demonstrate ZeroDivisionError handling."""
        numbers = [10, 5, 0, 3]
        results = []
        
        for i, num in enumerate(numbers[:-1]):
            try:
                result = num / numbers[i + 1]
                results.append(result)
                print(f"  {num} / {numbers[i + 1]} = {result}")
            except ZeroDivisionError as e:
                error_msg = f"Cannot divide {num} by zero"
                print(f"  ❌ {error_msg}")
                results.append(float('inf'))  # Handle gracefully
                logger.warning(f"Division by zero: {error_msg}")
        
        print(f"  Results: {results}")
    
    def _demo_type_error(self):
        """Demonstrate TypeError handling."""
        test_data = [
            ("5", 3),      # String + int
            ([1, 2], "3"), # List + string
            (None, 5),     # None + int
            (10, 2)        # Valid case
        ]
        
        for a, b in test_data:
            try:
                result = a + b
                print(f"  {a} + {b} = {result}")
            except TypeError as e:
                print(f"  ❌ TypeError: Cannot add {type(a).__name__} and {type(b).__name__}")
                # Attempt type conversion
                try:
                    if isinstance(a, str) and isinstance(b, (int, float)):
                        result = float(a) + b
                    elif isinstance(a, (int, float)) and isinstance(b, str):
                        result = a + float(b)
                    else:
                        result = str(a) + str(b)  # Convert both to strings
                    print(f"  ✅ Recovered: {result}")
                except (ValueError, TypeError):
                    print(f"  ❌ Cannot recover from type mismatch")
    
    def _demo_value_error(self):
        """Demonstrate ValueError handling."""
        conversion_tests = [
            ("123", int),
            ("45.67", float),
            ("invalid", int),
            ("2023-13-45", None),  # Invalid date
            ("", int)
        ]
        
        for value, conversion_type in conversion_tests:
            try:
                if conversion_type:
                    result = conversion_type(value)
                    print(f"  Converted '{value}' to {conversion_type.__name__}: {result}")
                else:
                    # Date parsing example
                    from datetime import datetime
                    result = datetime.strptime(value, "%Y-%m-%d")
                    print(f"  Parsed date '{value}': {result}")
            except ValueError as e:
                print(f"  ❌ ValueError: Cannot convert '{value}' - {e}")
                # Provide default or alternative
                if conversion_type == int:
                    default_value = 0
                elif conversion_type == float:
                    default_value = 0.0
                else:
                    default_value = None
                print(f"  ✅ Using default value: {default_value}")
    
    def _demo_index_error(self):
        """Demonstrate IndexError handling."""
        data = [10, 20, 30, 40, 50]
        indices_to_test = [0, 2, 5, -1, -10, 100]
        
        print(f"  List: {data}")
        for index in indices_to_test:
            try:
                value = data[index]
                print(f"  data[{index}] = {value}")
            except IndexError as e:
                print(f"  ❌ IndexError: Index {index} is out of range")
                # Safe access with bounds checking
                if -len(data) <= index < len(data):
                    value = data[index]
                    print(f"  ✅ Safe access: {value}")
                else:
                    print(f"  ✅ Using default value: None")
    
    def _demo_key_error(self):
        """Demonstrate KeyError handling."""
        user_data = {
            "name": "John Doe",
            "age": 30,
            "email": "john@example.com"
        }
        
        keys_to_test = ["name", "age", "phone", "address", "email"]
        
        print(f"  Dictionary: {user_data}")
        for key in keys_to_test:
            try:
                value = user_data[key]
                print(f"  user_data['{key}'] = {value}")
            except KeyError as e:
                print(f"  ❌ KeyError: Key '{key}' not found")
                # Use get() method with default
                default_value = user_data.get(key, "Not provided")
                print(f"  ✅ Using .get() with default: {default_value}")
    
    def _demo_file_not_found(self):
        """Demonstrate FileNotFoundError handling."""
        files_to_test = [
            "existing_file.txt",
            "nonexistent_file.txt",
            "config.json",
            "/invalid/path/file.txt"
        ]
        
        # Create one test file
        test_file = Path("existing_file.txt")
        test_file.write_text("This is a test file", encoding='utf-8')
        
        for filename in files_to_test:
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    content = f.read()
                    print(f"  ✅ Read '{filename}': {len(content)} characters")
            except FileNotFoundError as e:
                print(f"  ❌ FileNotFoundError: '{filename}' not found")
                # Create file with default content if needed
                if not filename.startswith('/'):  # Skip invalid paths
                    try:
                        with open(filename, 'w', encoding='utf-8') as f:
                            f.write("Default content")
                        print(f"  ✅ Created '{filename}' with default content")
                    except OSError:
                        print(f"  ❌ Cannot create '{filename}'")
        
        # Cleanup
        for filename in files_to_test:
            try:
                Path(filename).unlink()
            except FileNotFoundError:
                pass
    
    def _demo_attribute_error(self):
        """Demonstrate AttributeError handling."""
        test_objects = [
            "Hello World",
            [1, 2, 3, 4],
            {"key": "value"},
            42,
            None
        ]
        
        attributes_to_test = ["upper", "append", "keys", "real", "nonexistent"]
        
        for obj in test_objects:
            print(f"  Object: {obj} (type: {type(obj).__name__})")
            for attr in attributes_to_test:
                try:
                    value = getattr(obj, attr)
                    if callable(value):
                        print(f"    ✅ Has method '{attr}'")
                    else:
                        print(f"    ✅ Has attribute '{attr}': {value}")
                except AttributeError:
                    print(f"    ❌ No attribute '{attr}'")
                    # Use hasattr() for safe checking
                    has_attr = hasattr(obj, attr)
                    print(f"    ✅ hasattr() check: {has_attr}")
            print()
    
    def _demo_import_error(self):
        """Demonstrate ImportError handling."""
        modules_to_test = [
            "os",              # Standard library - should work
            "sys",             # Standard library - should work
            "nonexistent_module",  # Should fail
            "numpy",           # May or may not be available
            "requests"         # May or may not be available
        ]
        
        for module_name in modules_to_test:
            try:
                module = __import__(module_name)
                print(f"  ✅ Successfully imported '{module_name}'")
                print(f"    Module path: {getattr(module, '__file__', 'Built-in')}")
            except ImportError as e:
                print(f"  ❌ ImportError: Cannot import '{module_name}' - {e}")
                # Suggest alternatives or graceful degradation
                alternatives = {
                    "numpy": "Consider using built-in math operations",
                    "requests": "Consider using urllib from standard library",
                    "pandas": "Consider using csv module for data processing"
                }
                if module_name in alternatives:
                    print(f"    ✅ Alternative: {alternatives[module_name]}")

def demonstrate_exception_hierarchy():
    """Demonstrate Python's exception hierarchy and inheritance."""
    print("=== Exception Hierarchy Demonstration ===\n")
    
    # Create a sample exception hierarchy
    test_exceptions = [
        Exception("Base exception"),
        ValueError("Invalid value"),
        TypeError("Type mismatch"),
        AttributeError("Missing attribute"),
        FileNotFoundError("File not found"),
        ZeroDivisionError("Division by zero"),
        KeyError("Missing key"),
        IndexError("Index out of range")
    ]
    
    print("Exception inheritance hierarchy:")
    for exc in test_exceptions:
        exc_type = type(exc)
        mro = exc_type.__mro__  # Method Resolution Order
        hierarchy = " -> ".join(cls.__name__ for cls in mro)
        print(f"  {exc_type.__name__}: {hierarchy}")
    print()
    
    # Demonstrate exception catching with inheritance
    print("Exception catching with inheritance:")
    for exc in test_exceptions:
        try:
            raise exc
        except ValueError as e:
            print(f"  Caught as ValueError: {e}")
        except LookupError as e:
            print(f"  Caught as LookupError: {e}")
        except ArithmeticError as e:
            print(f"  Caught as ArithmeticError: {e}")
        except Exception as e:
            print(f"  Caught as general Exception: {type(e).__name__}: {e}")

def demonstrate_try_except_finally():
    """Demonstrate try-except-finally block execution order."""
    print("=== Try-Except-Finally Demonstration ===\n")
    
    scenarios = [
        ("No exception", lambda: print("    Normal execution")),
        ("Exception caught", lambda: int("invalid")),
        ("Exception not caught", lambda: 1/0)  # Will be caught by outer handler
    ]
    
    for scenario_name, scenario_func in scenarios:
        print(f"--- Scenario: {scenario_name} ---")
        try:
            print("  Entering try block")
            scenario_func()
            print("  Try block completed successfully")
        except ValueError as e:
            print(f"  Caught ValueError in except block: {e}")
        except Exception as e:
            print(f"  Caught {type(e).__name__} in except block: {e}")
        else:
            print("  Executing else block (no exception occurred)")
        finally:
            print("  Executing finally block (always runs)")
        print()

def demonstrate_exception_chaining():
    """Demonstrate exception chaining and context."""
    print("=== Exception Chaining Demonstration ===\n")
    
    def process_data(data):
        """Function that may raise chained exceptions."""
        try:
            # Simulate data processing
            if not isinstance(data, list):
                raise TypeError(f"Expected list, got {type(data).__name__}")
            
            if len(data) == 0:
                raise ValueError("Data list cannot be empty")
            
            # Simulate division operation
            result = 100 / data[0]
            return result
            
        except (TypeError, ValueError) as e:
            # Re-raise with additional context
            raise RuntimeError(f"Data processing failed: {e}") from e
        except ZeroDivisionError as e:
            # Chain exception with from clause
            raise ValueError("Cannot process data with zero values") from e
    
    test_cases = [
        [10, 20, 30],  # Valid case
        "invalid",     # TypeError
        [],            # ValueError (empty)
        [0, 1, 2]      # ZeroDivisionError
    ]
    
    for i, test_data in enumerate(test_cases, 1):
        print(f"--- Test Case {i}: {test_data} ---")
        try:
            result = process_data(test_data)
            print(f"  ✅ Result: {result}")
        except Exception as e:
            print(f"  ❌ {type(e).__name__}: {e}")
            
            # Show exception chain
            if e.__cause__:
                print(f"  Caused by: {type(e.__cause__).__name__}: {e.__cause__}")
            if e.__context__:
                print(f"  Context: {type(e.__context__).__name__}: {e.__context__}")
            
            # Print full traceback for debugging
            print("  Full traceback:")
            traceback.print_exc()
        print()

if __name__ == "__main__":
    print("Python Exception Handling Fundamentals\n")
    print("=" * 50)
    
    # Run demonstrations
    demonstrator = ExceptionDemonstrator()
    demonstrator.demonstrate_basic_exceptions()
    
    print(f"Summary: {demonstrator.success_count} successful demonstrations, "
          f"{demonstrator.error_count} errors encountered")
    
    if demonstrator.error_log:
        print("Error log:")
        for error in demonstrator.error_log:
            print(f"  - {error}")
    
    print("\n" + "=" * 50)
    demonstrate_exception_hierarchy()
    
    print("=" * 50)
    demonstrate_try_except_finally()
    
    print("=" * 50)
    demonstrate_exception_chaining()
```

#### Part B: Advanced Exception Handling Patterns

```python
# File: basic_exceptions/advanced_patterns.py
"""
Advanced exception handling patterns and techniques.

This module demonstrates sophisticated error handling strategies
including context managers, exception suppression, and error recovery.
"""

import contextlib
import warnings
import sys
import time
import random
from typing import Any, Optional, Generator, Callable, Type
from functools import wraps
from dataclasses import dataclass
from enum import Enum

class ErrorSeverity(Enum):
    """Error severity levels for categorization."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

@dataclass
class ErrorInfo:
    """Structured error information for advanced handling."""
    exception_type: Type[Exception]
    message: str
    severity: ErrorSeverity
    timestamp: float
    context: dict
    recoverable: bool = True

class AdvancedExceptionHandler:
    """Advanced exception handling with categorization and recovery."""
    
    def __init__(self):
        """Initialize the advanced exception handler."""
        self.error_history = []
        self.recovery_strategies = {}
        self.suppressed_exceptions = set()
    
    def register_recovery_strategy(self, exception_type: Type[Exception], 
                                 strategy: Callable[[Exception], Any]):
        """Register a recovery strategy for specific exception types."""
        self.recovery_strategies[exception_type] = strategy
    
    def suppress_exception_type(self, exception_type: Type[Exception]):
        """Add exception type to suppression list."""
        self.suppressed_exceptions.add(exception_type)
    
    def handle_with_recovery(self, func: Callable, *args, **kwargs) -> Any:
        """Execute function with automatic error recovery."""
        try:
            return func(*args, **kwargs)
        except Exception as e:
            error_info = ErrorInfo(
                exception_type=type(e),
                message=str(e),
                severity=self._determine_severity(e),
                timestamp=time.time(),
                context={'function': func.__name__, 'args': args, 'kwargs': kwargs}
            )
            
            self.error_history.append(error_info)
            
            # Check if exception should be suppressed
            if type(e) in self.suppressed_exceptions:
                print(f"Suppressed {type(e).__name__}: {e}")
                return None
            
            # Attempt recovery
            if type(e) in self.recovery_strategies:
                print(f"Attempting recovery for {type(e).__name__}")
                return self.recovery_strategies[type(e)](e)
            
            # Re-raise if no recovery strategy
            raise
    
    def _determine_severity(self, exception: Exception) -> ErrorSeverity:
        """Determine error severity based on exception type and context."""
        critical_exceptions = (SystemExit, KeyboardInterrupt, MemoryError)
        high_severity = (OSError, RuntimeError, ImportError)
        medium_severity = (ValueError, TypeError, AttributeError)
        
        if isinstance(exception, critical_exceptions):
            return ErrorSeverity.CRITICAL
        elif isinstance(exception, high_severity):
            return ErrorSeverity.HIGH
        elif isinstance(exception, medium_severity):
            return ErrorSeverity.MEDIUM
        else:
            return ErrorSeverity.LOW

# Decorator for automatic exception handling
def handle_exceptions(default_return=None, log_errors=True, 
                     suppress_types=None, max_retries=0):
    """
    Decorator for automatic exception handling with configurable behavior.
    
    Args:
        default_return: Value to return if exception occurs
        log_errors: Whether to log exceptions
        suppress_types: List of exception types to suppress
        max_retries: Number of retry attempts
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            suppress_types_set = set(suppress_types or [])
            
            for attempt in range(max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if type(e) in suppress_types_set:
                        if log_errors:
                            print(f"Suppressed {type(e).__name__} in {func.__name__}: {e}")
                        return default_return
                    
                    if attempt < max_retries:
                        if log_errors:
                            print(f"Retry {attempt + 1}/{max_retries} for {func.__name__}: {e}")
                        time.sleep(0.1 * (attempt + 1))  # Exponential backoff
                        continue
                    
                    if log_errors:
                        print(f"Error in {func.__name__}: {type(e).__name__}: {e}")
                    
                    if default_return is not None:
                        return default_return
                    raise
            
            return default_return
        return wrapper
    return decorator

# Context manager for exception handling
@contextlib.contextmanager
def error_context(description: str, suppress_errors=False, 
                 error_callback=None) -> Generator[None, None, None]:
    """
    Context manager for handling exceptions with custom behavior.
    
    Args:
        description: Description of the operation
        suppress_errors: Whether to suppress exceptions
        error_callback: Function to call when exception occurs
    """
    print(f"Starting: {description}")
    try:
        yield
        print(f"Completed: {description}")
    except Exception as e:
        error_msg = f"Error in {description}: {type(e).__name__}: {e}"
        print(f"❌ {error_msg}")
        
        if error_callback:
            try:
                error_callback(e)
            except Exception as callback_error:
                print(f"Error in callback: {callback_error}")
        
        if not suppress_errors:
            raise
        print(f"Suppressed error in: {description}")

def demonstrate_context_managers():
    """Demonstrate custom context managers for error handling."""
    print("=== Context Manager Error Handling ===\n")
    
    # Example 1: Suppressing specific errors
    with error_context("File operation", suppress_errors=True):
        with open("nonexistent_file.txt", 'r') as f:
            content = f.read()
    
    # Example 2: Error callback
    def error_handler(exception):
        print(f"Custom error handler called: {exception}")
    
    with error_context("Division operation", error_callback=error_handler):
        result = 10 / 0  # This will trigger the callback
    
    # Example 3: Re-raising errors
    try:
        with error_context("Critical operation", suppress_errors=False):
            raise ValueError("Critical error that should not be suppressed")
    except ValueError as e:
        print(f"Caught re-raised error: {e}")

def demonstrate_decorators():
    """Demonstrate decorator-based exception handling."""
    print("\n=== Decorator-Based Error Handling ===\n")
    
    @handle_exceptions(default_return=0, log_errors=True)
    def safe_division(a, b):
        """Division with automatic error handling."""
        return a / b
    
    @handle_exceptions(default_return=[], suppress_types=[ValueError])
    def safe_list_creation(size):
        """List creation with exception suppression."""
        if size < 0:
            raise ValueError("Size cannot be negative")
        return list(range(size))
    
    @handle_exceptions(max_retries=3, log_errors=True)
    def unreliable_operation():
        """Simulate unreliable operation that might fail."""
        if random.random() < 0.7:  # 70% chance of failure
            raise ConnectionError("Network connection failed")
        return "Operation successful"
    
    # Test the decorated functions
    print("Testing safe_division:")
    print(f"  10 / 2 = {safe_division(10, 2)}")
    print(f"  10 / 0 = {safe_division(10, 0)}")
    
    print("\nTesting safe_list_creation:")
    print(f"  size=5: {safe_list_creation(5)}")
    print(f"  size=-1: {safe_list_creation(-1)}")
    
    print("\nTesting unreliable_operation:")
    result = unreliable_operation()
    print(f"  Result: {result}")

def demonstrate_exception_groups():
    """Demonstrate exception groups (Python 3.11+ feature)."""
    print("\n=== Exception Groups (Python 3.11+) ===\n")
    
    # For Python versions < 3.11, simulate exception groups
    class SimulatedExceptionGroup:
        """Simulated exception group for demonstration."""
        
        def __init__(self, message, exceptions):
            self.message = message
            self.exceptions = exceptions
        
        def __str__(self):
            return f"{self.message} ({len(self.exceptions)} exceptions)"
    
    def process_multiple_items(items):
        """Process multiple items and collect exceptions."""
        exceptions = []
        results = []
        
        for item in items:
            try:
                if isinstance(item, str):
                    result = len(item)
                elif isinstance(item, (int, float)):
                    result = item * 2
                else:
                    raise TypeError(f"Unsupported type: {type(item)}")
                results.append(result)
            except Exception as e:
                exceptions.append(e)
        
        if exceptions:
            # In Python 3.11+, you would use: raise ExceptionGroup("Processing errors", exceptions)
            group = SimulatedExceptionGroup("Processing errors", exceptions)
            print(f"❌ {group}")
            for i, exc in enumerate(exceptions):
                print(f"  Exception {i+1}: {type(exc).__name__}: {exc}")
        
        return results
    
    # Test exception groups
    test_items = ["hello", 42, [1, 2, 3], "world", None, 3.14]
    results = process_multiple_items(test_items)
    print(f"Successfully processed results: {results}")

if __name__ == "__main__":
    print("Advanced Exception Handling Patterns\n")
    print("=" * 50)
    
    # Demonstrate advanced handler
    handler = AdvancedExceptionHandler()
    
    # Register recovery strategies
    handler.register_recovery_strategy(
        ZeroDivisionError, 
        lambda e: float('inf')
    )
    handler.register_recovery_strategy(
        ValueError, 
        lambda e: "default_value"
    )
    
    # Test recovery
    def test_function(value):
        if value == 0:
            return 10 / value
        elif value < 0:
            raise ValueError("Negative values not allowed")
        else:
            return value * 2
    
    test_values = [5, 0, -1, 10]
    for value in test_values:
        result = handler.handle_with_recovery(test_function, value)
        print(f"test_function({value}) = {result}")
    
    print("\n" + "=" * 50)
    demonstrate_context_managers()
    
    print("\n" + "=" * 50)
    demonstrate_decorators()
    
    print("\n" + "=" * 50)
    demonstrate_exception_groups()
```

### Exercise 3: Error Recovery and Resilient Systems

**Objective**: Implement robust error recovery mechanisms and fault-tolerant systems
**Time Estimate**: 75 minutes
**Difficulty**: Advanced

#### Part A: Retry Mechanisms and Circuit Breakers

```python
# File: error_recovery/resilient_systems.py
"""
Resilient Systems with Error Recovery Mechanisms

This module demonstrates advanced error recovery patterns including
retry mechanisms, circuit breakers, and fault tolerance strategies.

Author: Student Name
Date: 2025-08-06
Version: 1.0
"""

import time
import random
import threading
from typing import Any, Callable, Dict, List, Optional, Union, Tuple
from datetime import datetime, timedelta
from enum import Enum
from dataclasses import dataclass, field
from functools import wraps
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class RetryStrategy(Enum):
    """Different retry strategies for error recovery."""
    FIXED_DELAY = "fixed_delay"
    EXPONENTIAL_BACKOFF = "exponential_backoff"
    LINEAR_BACKOFF = "linear_backoff"
    RANDOM_JITTER = "random_jitter"

class CircuitState(Enum):
    """Circuit breaker states."""
    CLOSED = "closed"      # Normal operation
    OPEN = "open"          # Circuit is open, failing fast
    HALF_OPEN = "half_open"  # Testing if service has recovered

@dataclass
class RetryConfig:
    """Configuration for retry mechanisms."""
    max_attempts: int = 3
    strategy: RetryStrategy = RetryStrategy.EXPONENTIAL_BACKOFF
    base_delay: float = 1.0
    max_delay: float = 60.0
    backoff_multiplier: float = 2.0
    jitter_range: float = 0.1
    retry_on: Tuple[type, ...] = (Exception,)
    stop_on: Tuple[type, ...] = ()

@dataclass
class CircuitBreakerConfig:
    """Configuration for circuit breaker."""
    failure_threshold: int = 5
    recovery_timeout: float = 60.0
    success_threshold: int = 3  # For half-open state
    monitor_window: float = 300.0  # 5 minutes

class RetryMechanism:
    """Advanced retry mechanism with multiple strategies."""
    
    def __init__(self, config: RetryConfig):
        """Initialize retry mechanism with configuration."""
        self.config = config
        self.attempt_history = []
    
    def __call__(self, func: Callable) -> Callable:
        """Decorator for adding retry functionality."""
        @wraps(func)
        def wrapper(*args, **kwargs):
            return self.execute_with_retry(func, *args, **kwargs)
        return wrapper
    
    def execute_with_retry(self, func: Callable, *args, **kwargs) -> Any:
        """Execute function with retry logic."""
        last_exception = None
        
        for attempt in range(self.config.max_attempts):
            try:
                # Record attempt
                attempt_start = time.time()
                result = func(*args, **kwargs)
                
                # Record successful attempt
                self.attempt_history.append({
                    'attempt': attempt + 1,
                    'success': True,
                    'duration': time.time() - attempt_start,
                    'timestamp': datetime.now()
                })
                
                if attempt > 0:
                    logger.info(f"Function {func.__name__} succeeded on attempt {attempt + 1}")
                
                return result
                
            except Exception as e:
                last_exception = e
                
                # Record failed attempt
                self.attempt_history.append({
                    'attempt': attempt + 1,
                    'success': False,
                    'exception': str(e),
                    'exception_type': type(e).__name__,
                    'duration': time.time() - attempt_start,
                    'timestamp': datetime.now()
                })
                
                # Check if we should stop retrying
                if any(isinstance(e, exc_type) for exc_type in self.config.stop_on):
                    logger.warning(f"Stopping retry for {func.__name__} due to {type(e).__name__}")
                    raise e
                
                # Check if this exception type should trigger retry
                if not any(isinstance(e, exc_type) for exc_type in self.config.retry_on):
                    logger.warning(f"Not retrying {func.__name__} for {type(e).__name__}")
                    raise e
                
                # Calculate delay for next attempt
                if attempt < self.config.max_attempts - 1:
                    delay = self._calculate_delay(attempt)
                    logger.warning(
                        f"Attempt {attempt + 1} failed for {func.__name__}: {e}. "
                        f"Retrying in {delay:.2f} seconds..."
                    )
                    time.sleep(delay)
                else:
                    logger.error(f"All {self.config.max_attempts} attempts failed for {func.__name__}")
        
        # All attempts failed
        raise last_exception
    
    def _calculate_delay(self, attempt: int) -> float:
        """Calculate delay based on retry strategy."""
        if self.config.strategy == RetryStrategy.FIXED_DELAY:
            delay = self.config.base_delay
        
        elif self.config.strategy == RetryStrategy.EXPONENTIAL_BACKOFF:
            delay = self.config.base_delay * (self.config.backoff_multiplier ** attempt)
        
        elif self.config.strategy == RetryStrategy.LINEAR_BACKOFF:
            delay = self.config.base_delay * (attempt + 1)
        
        elif self.config.strategy == RetryStrategy.RANDOM_JITTER:
            base_delay = self.config.base_delay * (self.config.backoff_multiplier ** attempt)
            jitter = random.uniform(-self.config.jitter_range, self.config.jitter_range) * base_delay
            delay = base_delay + jitter
        
        else:
            delay = self.config.base_delay
        
        # Ensure delay doesn't exceed maximum
        return min(delay, self.config.max_delay)

class CircuitBreaker:
    """Circuit breaker pattern for fault tolerance."""
    
    def __init__(self, config: CircuitBreakerConfig):
        """Initialize circuit breaker with configuration."""
        self.config = config
        self.state = CircuitState.CLOSED
        self.failure_count = 0
        self.last_failure_time = None
        self._lock = threading.Lock()
    
    def __call__(self, func: Callable) -> Callable:
        """Decorator for adding circuit breaker functionality."""
        @wraps(func)
        def wrapper(*args, **kwargs):
            return self.execute_with_circuit_breaker(func, *args, **kwargs)
        return wrapper
    
    def execute_with_circuit_breaker(self, func: Callable, *args, **kwargs) -> Any:
        """Execute function with circuit breaker protection."""
        with self._lock:
            current_state = self.state
        
        # Check if circuit is open
        if current_state == CircuitState.OPEN:
            if self._should_attempt_reset():
                self._transition_to_half_open()
            else:
                raise CircuitBreakerOpenError(
                    f"Circuit breaker is OPEN for {func.__name__}. "
                    f"Failing fast to prevent cascade failures."
                )
        
        try:
            # Execute the function
            result = func(*args, **kwargs)
            self._record_success()
            return result
            
        except Exception as e:
            self._record_failure()
            raise e
    
    def _record_success(self):
        """Record successful execution."""
        with self._lock:
            if self.state == CircuitState.HALF_OPEN:
                self._transition_to_closed()
            self.failure_count = 0
    
    def _record_failure(self):
        """Record failed execution."""
        with self._lock:
            self.failure_count += 1
            self.last_failure_time = datetime.now()
            
            if (self.state == CircuitState.CLOSED and 
                self.failure_count >= self.config.failure_threshold):
                self._transition_to_open()
            elif self.state == CircuitState.HALF_OPEN:
                self._transition_to_open()
    
    def _should_attempt_reset(self) -> bool:
        """Check if enough time has passed to attempt reset."""
        if not self.last_failure_time:
            return True
        
        time_since_failure = datetime.now() - self.last_failure_time
        return time_since_failure.total_seconds() >= self.config.recovery_timeout
    
    def _transition_to_open(self):
        """Transition circuit breaker to OPEN state."""
        self.state = CircuitState.OPEN
        logger.warning(f"Circuit breaker transitioned to OPEN state")
    
    def _transition_to_half_open(self):
        """Transition circuit breaker to HALF_OPEN state."""
        self.state = CircuitState.HALF_OPEN
        logger.info(f"Circuit breaker transitioned to HALF_OPEN state")
    
    def _transition_to_closed(self):
        """Transition circuit breaker to CLOSED state."""
        self.state = CircuitState.CLOSED
        logger.info(f"Circuit breaker transitioned to CLOSED state")

class CircuitBreakerOpenError(Exception):
    """Raised when circuit breaker is in OPEN state."""
    pass

# Demonstration functions
def demonstrate_retry_mechanisms():
    """Demonstrate different retry mechanisms."""
    print("=== Retry Mechanisms Demonstration ===\n")
    
    # Simulate unreliable function
    def unreliable_function(success_rate: float = 0.3):
        if random.random() < success_rate:
            return "Success!"
        else:
            raise ConnectionError("Service temporarily unavailable")
    
    # Test exponential backoff
    retry_config = RetryConfig(
        max_attempts=5,
        strategy=RetryStrategy.EXPONENTIAL_BACKOFF,
        base_delay=0.1,  # Fast for demo
        retry_on=(ConnectionError,)
    )
    
    retry_mechanism = RetryMechanism(retry_config)
    
    try:
        result = retry_mechanism.execute_with_retry(unreliable_function, 0.4)
        print(f"✅ {result}")
    except Exception as e:
        print(f"❌ Final failure: {e}")

def demonstrate_circuit_breaker():
    """Demonstrate circuit breaker pattern."""
    print("\n=== Circuit Breaker Demonstration ===\n")
    
    # Simulate failing service
    failure_count = 0
    
    def failing_service():
        nonlocal failure_count
        failure_count += 1
        if failure_count <= 8:  # Fail first 8 calls
            raise RuntimeError(f"Service is down (call {failure_count})")
        return f"Service recovered (call {failure_count})"
    
    circuit_config = CircuitBreakerConfig(
        failure_threshold=3,
        recovery_timeout=1.0,  # 1 second for demo
        success_threshold=1
    )
    
    circuit_breaker = CircuitBreaker(circuit_config)
    
    # Simulate multiple calls
    for i in range(15):
        try:
            result = circuit_breaker.execute_with_circuit_breaker(failing_service)
            print(f"Call {i+1}: ✅ {result}")
        except CircuitBreakerOpenError as e:
            print(f"Call {i+1}: 🔒 Circuit breaker is OPEN")
        except Exception as e:
            print(f"Call {i+1}: ❌ {e}")
        
        time.sleep(0.2)  # Brief pause

if __name__ == "__main__":
    demonstrate_retry_mechanisms()
    demonstrate_circuit_breaker()
```

### Exercise 4: Logging and Debugging Systems

**Objective**: Implement comprehensive logging and debugging systems for error analysis
**Time Estimate**: 60 minutes
**Difficulty**: Intermediate to Advanced

#### Part A: Structured Logging and Error Tracking

```python
# File: logging_systems/advanced_logging.py
"""
Advanced Logging and Debugging Systems

This module demonstrates comprehensive logging strategies,
error tracking, and debugging techniques for production systems.

Author: Student Name
Date: 2025-08-06
Version: 1.0
"""

import logging
import logging.handlers
import traceback
import sys
import json
import time
import threading
from typing import Any, Dict, List, Optional, Callable
from datetime import datetime
from pathlib import Path
from dataclasses import dataclass, asdict
from enum import Enum
import uuid

class LogLevel(Enum):
    """Extended log levels for application logging."""
    TRACE = 5
    DEBUG = 10
    INFO = 20
    WARNING = 30
    ERROR = 40
    CRITICAL = 50
    AUDIT = 60

@dataclass
class ErrorContext:
    """Structured error context information."""
    error_id: str
    timestamp: datetime
    exception_type: str
    exception_message: str
    stack_trace: List[str]
    function_name: str
    module_name: str
    user_id: Optional[str] = None
    session_id: Optional[str] = None
    request_id: Optional[str] = None
    additional_data: Optional[Dict[str, Any]] = None

class StructuredFormatter(logging.Formatter):
    """Custom formatter for structured JSON logging."""
    
    def format(self, record):
        """Format log record as structured JSON."""
        log_entry = {
            'timestamp': datetime.fromtimestamp(record.created).isoformat(),
            'level': record.levelname,
            'logger': record.name,
            'message': record.getMessage(),
            'module': record.module,
            'function': record.funcName,
            'line': record.lineno,
            'process': record.process,
            'thread': record.thread
        }
        
        # Add exception information if present
        if record.exc_info:
            log_entry['exception'] = {
                'type': record.exc_info[0].__name__,
                'message': str(record.exc_info[1]),
                'traceback': traceback.format_exception(*record.exc_info)
            }
        
        # Add custom fields from extra
        for key, value in record.__dict__.items():
            if key not in log_entry and not key.startswith('_'):
                log_entry[key] = value
        
        return json.dumps(log_entry, default=str, indent=2)

class ErrorTracker:
    """Advanced error tracking and analysis system."""
    
    def __init__(self, log_directory: str = "logs"):
        """Initialize error tracker."""
        self.log_directory = Path(log_directory)
        self.log_directory.mkdir(exist_ok=True)
        
        self.errors = []
        self.error_patterns = {}
        self.setup_logging()
    
    def setup_logging(self):
        """Set up comprehensive logging configuration."""
        # Create formatters
        detailed_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s'
        )
        
        json_formatter = StructuredFormatter()
        
        # File handlers
        error_handler = logging.handlers.RotatingFileHandler(
            self.log_directory / "errors.log",
            maxBytes=10*1024*1024,  # 10MB
            backupCount=5
        )
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(detailed_formatter)
        
        debug_handler = logging.handlers.RotatingFileHandler(
            self.log_directory / "debug.log",
            maxBytes=50*1024*1024,  # 50MB
            backupCount=3
        )
        debug_handler.setLevel(logging.DEBUG)
        debug_handler.setFormatter(detailed_formatter)
        
        json_handler = logging.handlers.RotatingFileHandler(
            self.log_directory / "structured.log",
            maxBytes=20*1024*1024,  # 20MB
            backupCount=5
        )
        json_handler.setLevel(logging.INFO)
        json_handler.setFormatter(json_formatter)
        
        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(detailed_formatter)
        
        # Configure root logger
        root_logger = logging.getLogger()
        root_logger.setLevel(logging.DEBUG)
        
        # Clear existing handlers
        root_logger.handlers.clear()
        
        # Add handlers
        root_logger.addHandler(error_handler)
        root_logger.addHandler(debug_handler)
        root_logger.addHandler(json_handler)
        root_logger.addHandler(console_handler)
        
        # Create application logger
        self.logger = logging.getLogger('ErrorTracker')
    
    def track_error(self, exception: Exception, context: Dict[str, Any] = None) -> str:
        """Track an error with comprehensive context."""
        error_id = str(uuid.uuid4())[:8]
        
        # Extract stack trace information
        tb = traceback.extract_tb(exception.__traceback__)
        stack_trace = traceback.format_list(tb)
        
        # Get caller information
        frame = sys._getframe(1)
        function_name = frame.f_code.co_name
        module_name = frame.f_globals.get('__name__', 'unknown')
        
        # Create error context
        error_context = ErrorContext(
            error_id=error_id,
            timestamp=datetime.now(),
            exception_type=type(exception).__name__,
            exception_message=str(exception),
            stack_trace=stack_trace,
            function_name=function_name,
            module_name=module_name,
            additional_data=context or {}
        )
        
        self.errors.append(error_context)
        
        # Log the error
        self.logger.error(
            f"Error tracked: {error_context.exception_type}",
            extra={
                'error_id': error_id,
                'exception_type': error_context.exception_type,
                'exception_message': error_context.exception_message,
                'function_name': function_name,
                'module_name': module_name,
                'context': context or {}
            },
            exc_info=(type(exception), exception, exception.__traceback__)
        )
        
        # Update error patterns
        self._update_error_patterns(error_context)
        
        return error_id
    
    def _update_error_patterns(self, error_context: ErrorContext):
        """Update error pattern analysis."""
        pattern_key = f"{error_context.exception_type}:{error_context.function_name}"
        
        if pattern_key not in self.error_patterns:
            self.error_patterns[pattern_key] = {
                'count': 0,
                'first_seen': error_context.timestamp,
                'last_seen': error_context.timestamp,
                'error_ids': []
            }
        
        pattern = self.error_patterns[pattern_key]
        pattern['count'] += 1
        pattern['last_seen'] = error_context.timestamp
        pattern['error_ids'].append(error_context.error_id)
        
        # Keep only last 10 error IDs
        if len(pattern['error_ids']) > 10:
            pattern['error_ids'] = pattern['error_ids'][-10:]
    
    def get_error_analysis(self) -> Dict[str, Any]:
        """Get comprehensive error analysis."""
        if not self.errors:
            return {'total_errors': 0}
        
        # Group errors by type
        error_types = {}
        for error in self.errors:
            error_type = error.exception_type
            if error_type not in error_types:
                error_types[error_type] = []
            error_types[error_type].append(error)
        
        # Calculate statistics
        analysis = {
            'total_errors': len(self.errors),
            'unique_error_types': len(error_types),
            'error_types': {
                error_type: len(errors) 
                for error_type, errors in error_types.items()
            },
            'most_common_errors': sorted(
                error_types.items(), 
                key=lambda x: len(x[1]), 
                reverse=True
            )[:5],
            'error_patterns': self.error_patterns,
            'recent_errors': [
                {
                    'error_id': error.error_id,
                    'timestamp': error.timestamp.isoformat(),
                    'type': error.exception_type,
                    'message': error.exception_message,
                    'function': error.function_name
                }
                for error in sorted(self.errors, key=lambda x: x.timestamp, reverse=True)[:10]
            ]
        }
        
        return analysis

class PerformanceProfiler:
    """Performance profiling and monitoring."""
    
    def __init__(self):
        """Initialize performance profiler."""
        self.function_stats = {}
        self.logger = logging.getLogger('PerformanceProfiler')
    
    def profile_function(self, func: Callable) -> Callable:
        """Decorator to profile function performance."""
        def wrapper(*args, **kwargs):
            start_time = time.time()
            function_name = f"{func.__module__}.{func.__name__}"
            
            try:
                result = func(*args, **kwargs)
                execution_time = time.time() - start_time
                
                # Update statistics
                self._update_stats(function_name, execution_time, True)
                
                # Log performance
                self.logger.debug(
                    f"Function executed successfully",
                    extra={
                        'function_name': function_name,
                        'execution_time': execution_time,
                        'success': True
                    }
                )
                
                return result
                
            except Exception as e:
                execution_time = time.time() - start_time
                
                # Update statistics
                self._update_stats(function_name, execution_time, False)
                
                # Log error with performance context
                self.logger.error(
                    f"Function failed after {execution_time:.4f}s",
                    extra={
                        'function_name': function_name,
                        'execution_time': execution_time,
                        'success': False,
                        'exception_type': type(e).__name__,
                        'exception_message': str(e)
                    },
                    exc_info=True
                )
                
                raise
        
        return wrapper
    
    def _update_stats(self, function_name: str, execution_time: float, success: bool):
        """Update function statistics."""
        if function_name not in self.function_stats:
            self.function_stats[function_name] = {
                'call_count': 0,
                'success_count': 0,
                'failure_count': 0,
                'total_time': 0.0,
                'min_time': float('inf'),
                'max_time': 0.0,
                'avg_time': 0.0
            }
        
        stats = self.function_stats[function_name]
        stats['call_count'] += 1
        stats['total_time'] += execution_time
        
        if success:
            stats['success_count'] += 1
        else:
            stats['failure_count'] += 1
        
        stats['min_time'] = min(stats['min_time'], execution_time)
        stats['max_time'] = max(stats['max_time'], execution_time)
        stats['avg_time'] = stats['total_time'] / stats['call_count']
    
    def get_performance_report(self) -> Dict[str, Any]:
        """Get performance analysis report."""
        return {
            'function_stats': self.function_stats,
            'slowest_functions': sorted(
                self.function_stats.items(),
                key=lambda x: x[1]['avg_time'],
                reverse=True
            )[:10],
            'most_called_functions': sorted(
                self.function_stats.items(),
                key=lambda x: x[1]['call_count'],
                reverse=True
            )[:10],
            'functions_with_failures': {
                name: stats for name, stats in self.function_stats.items()
                if stats['failure_count'] > 0
            }
        }

def demonstrate_error_tracking():
    """Demonstrate error tracking and logging."""
    print("=== Error Tracking Demonstration ===\n")
    
    # Initialize error tracker
    tracker = ErrorTracker()
    profiler = PerformanceProfiler()
    
    # Simulate various errors
    @profiler.profile_function
    def divide_numbers(a: float, b: float) -> float:
        """Function that may cause division by zero."""
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b
    
    @profiler.profile_function
    def process_data(data: List[Any]) -> Dict[str, Any]:
        """Function that processes data and may fail."""
        if not data:
            raise ValueError("Data list cannot be empty")
        
        if not isinstance(data, list):
            raise TypeError("Data must be a list")
        
        # Simulate processing time
        time.sleep(0.1)
        
        return {
            'processed_items': len(data),
            'first_item': data[0],
            'last_item': data[-1]
        }
    
    # Test scenarios
    test_cases = [
        (divide_numbers, (10, 2)),
        (divide_numbers, (10, 0)),  # Will cause ZeroDivisionError
        (process_data, ([1, 2, 3, 4])),
        (process_data, ([])),  # Will cause ValueError
        (process_data, ("not a list",)),  # Will cause TypeError
        (divide_numbers, (5, 2.5)),
        (divide_numbers, (8, 0)),  # Another ZeroDivisionError
    ]
    
    for func, args in test_cases:
        try:
            result = func(*args)
            print(f"✅ {func.__name__}{args} = {result}")
        except Exception as e:
            error_id = tracker.track_error(e, {
                'function': func.__name__,
                'arguments': args,
                'user_action': 'test_simulation'
            })
            print(f"❌ {func.__name__}{args} failed: {e} (Error ID: {error_id})")
    
    # Get analysis
    print("\n--- Error Analysis ---")
    analysis = tracker.get_error_analysis()
    print(f"Total errors: {analysis['total_errors']}")
    print(f"Unique error types: {analysis['unique_error_types']}")
    print("Error types:", analysis['error_types'])
    
    print("\n--- Performance Report ---")
    perf_report = profiler.get_performance_report()
    print("Function statistics:")
    for name, stats in perf_report['function_stats'].items():
        success_rate = stats['success_count'] / stats['call_count'] * 100
        print(f"  {name}: {stats['call_count']} calls, "
              f"{success_rate:.1f}% success rate, "
              f"avg time: {stats['avg_time']:.4f}s")

### Exercise 5: Enterprise Error Handling Patterns

**Objective**: Implement enterprise-grade error handling for production systems
**Time Estimate**: 90 minutes
**Difficulty**: Advanced

#### Part A: Comprehensive Error Handling Framework

```python
# File: enterprise_patterns/error_handling_framework.py
"""
Enterprise Error Handling Framework

This module provides a comprehensive error handling framework
for enterprise applications with advanced monitoring and recovery.

Author: Student Name
Date: 2025-08-06
Version: 1.0
"""

import asyncio
import logging
import threading
import time
import json
import hashlib
from typing import Any, Dict, List, Optional, Callable, Union, Type
from datetime import datetime, timedelta
from dataclasses import dataclass, field, asdict
from enum import Enum
from collections import defaultdict, deque
from functools import wraps
import traceback
import sys

class SeverityLevel(Enum):
    """Error severity levels for enterprise systems."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"
    EMERGENCY = "emergency"

class ErrorCategory(Enum):
    """Error categories for classification and routing."""
    AUTHENTICATION = "authentication"
    AUTHORIZATION = "authorization"
    VALIDATION = "validation"
    BUSINESS_LOGIC = "business_logic"
    DATA_ACCESS = "data_access"
    EXTERNAL_SERVICE = "external_service"
    INFRASTRUCTURE = "infrastructure"
    CONFIGURATION = "configuration"
    SECURITY = "security"
    PERFORMANCE = "performance"

class AlertChannel(Enum):
    """Alert delivery channels."""
    EMAIL = "email"
    SMS = "sms"
    SLACK = "slack"
    PAGERDUTY = "pagerduty"
    WEBHOOK = "webhook"
    LOG_ONLY = "log_only"

@dataclass
class ErrorMetadata:
    """Comprehensive error metadata for enterprise tracking."""
    error_id: str
    correlation_id: str
    timestamp: datetime
    severity: SeverityLevel
    category: ErrorCategory
    source_system: str
    environment: str
    version: str
    user_id: Optional[str] = None
    session_id: Optional[str] = None
    request_id: Optional[str] = None
    transaction_id: Optional[str] = None
    feature_flag: Optional[str] = None
    customer_id: Optional[str] = None
    tenant_id: Optional[str] = None

@dataclass
class ErrorEvent:
    """Complete error event with context and metadata."""
    metadata: ErrorMetadata
    exception_type: str
    exception_message: str
    stack_trace: List[str]
    context: Dict[str, Any]
    resolution_status: str = "unresolved"
    assigned_to: Optional[str] = None
    resolution_notes: Optional[str] = None
    related_errors: List[str] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)

class AlertRule:
    """Rule for determining when and how to send alerts."""
    
    def __init__(self, 
                 name: str,
                 condition: Callable[[ErrorEvent], bool],
                 channels: List[AlertChannel],
                 throttle_minutes: int = 60,
                 max_alerts_per_hour: int = 10):
        """
        Initialize alert rule.
        
        Args:
            name: Rule name for identification
            condition: Function that returns True if alert should be sent
            channels: List of channels to send alerts through
            throttle_minutes: Minimum minutes between similar alerts
            max_alerts_per_hour: Maximum alerts per hour for this rule
        """
        self.name = name
        self.condition = condition
        self.channels = channels
        self.throttle_minutes = throttle_minutes
        self.max_alerts_per_hour = max_alerts_per_hour
        self.last_alert_time = None
        self.alert_count_this_hour = 0
        self.hour_start = datetime.now().replace(minute=0, second=0, microsecond=0)
    
    def should_alert(self, error_event: ErrorEvent) -> bool:
        """Determine if an alert should be sent for this error."""
        # Check if condition matches
        if not self.condition(error_event):
            return False
        
        # Check rate limiting
        now = datetime.now()
        
        # Reset hourly counter if needed
        current_hour = now.replace(minute=0, second=0, microsecond=0)
        if current_hour > self.hour_start:
            self.hour_start = current_hour
            self.alert_count_this_hour = 0
        
        # Check hourly limit
        if self.alert_count_this_hour >= self.max_alerts_per_hour:
            return False
        
        # Check throttling
        if (self.last_alert_time and 
            now - self.last_alert_time < timedelta(minutes=self.throttle_minutes)):
            return False
        
        return True
    
    def record_alert_sent(self):
        """Record that an alert was sent."""
        self.last_alert_time = datetime.now()
        self.alert_count_this_hour += 1

class ErrorAggregator:
    """Aggregates and analyzes error patterns."""
    
    def __init__(self, window_minutes: int = 60):
        """Initialize error aggregator."""
        self.window_minutes = window_minutes
        self.error_buckets = defaultdict(lambda: deque())
        self.patterns = {}
    
    def add_error(self, error_event: ErrorEvent):
        """Add error to aggregation buckets."""
        # Create bucket key
        bucket_key = f"{error_event.exception_type}:{error_event.metadata.category.value}"
        
        # Add to time-windowed bucket
        self.error_buckets[bucket_key].append(error_event)
        
        # Clean old entries
        self._clean_expired_errors(bucket_key)
        
        # Update patterns
        self._update_patterns(bucket_key, error_event)
    
    def _clean_expired_errors(self, bucket_key: str):
        """Remove errors outside the time window."""
        cutoff_time = datetime.now() - timedelta(minutes=self.window_minutes)
        bucket = self.error_buckets[bucket_key]
        
        while bucket and bucket[0].metadata.timestamp < cutoff_time:
            bucket.popleft()
    
    def _update_patterns(self, bucket_key: str, error_event: ErrorEvent):
        """Update error patterns for analysis."""
        if bucket_key not in self.patterns:
            self.patterns[bucket_key] = {
                'count': 0,
                'first_seen': error_event.metadata.timestamp,
                'last_seen': error_event.metadata.timestamp,
                'affected_users': set(),
                'affected_systems': set(),
                'common_context': {}
            }
        
        pattern = self.patterns[bucket_key]
        pattern['count'] += 1
        pattern['last_seen'] = error_event.metadata.timestamp
        
        if error_event.metadata.user_id:
            pattern['affected_users'].add(error_event.metadata.user_id)
        
        pattern['affected_systems'].add(error_event.metadata.source_system)
        
        # Analyze common context
        for key, value in error_event.context.items():
            if key not in pattern['common_context']:
                pattern['common_context'][key] = defaultdict(int)
            pattern['common_context'][key][str(value)] += 1
    
    def get_error_rate(self, bucket_key: str) -> float:
        """Get current error rate for a specific bucket."""
        bucket = self.error_buckets[bucket_key]
        return len(bucket) / self.window_minutes  # errors per minute
    
    def detect_anomalies(self) -> List[Dict[str, Any]]:
        """Detect error rate anomalies."""
        anomalies = []
        
        for bucket_key, bucket in self.error_buckets.items():
            error_rate = self.get_error_rate(bucket_key)
            
            # Simple anomaly detection - more than 5 errors per minute
            if error_rate > 5.0:
                anomalies.append({
                    'bucket_key': bucket_key,
                    'error_rate': error_rate,
                    'error_count': len(bucket),
                    'severity': 'high' if error_rate > 10.0 else 'medium',
                    'pattern': self.patterns.get(bucket_key, {})
                })
        
        return anomalies

class EnterpriseErrorHandler:
    """Enterprise-grade error handling system."""
    
    def __init__(self, 
                 source_system: str,
                 environment: str = "production",
                 version: str = "1.0.0"):
        """Initialize enterprise error handler."""
        self.source_system = source_system
        self.environment = environment
        self.version = version
        
        self.error_events = []
        self.alert_rules = []
        self.aggregator = ErrorAggregator()
        self.recovery_strategies = {}
        
        # Setup logging
        self.logger = logging.getLogger(f'EnterpriseErrorHandler.{source_system}')
        self._setup_logging()
    
    def _setup_logging(self):
        """Setup structured logging for enterprise systems."""
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - [%(correlation_id)s] - %(message)s'
        )
        
        handler = logging.StreamHandler()
        handler.setFormatter(formatter)
        
        self.logger.addHandler(handler)
        self.logger.setLevel(logging.INFO)
    
    def handle_error(self, 
                    exception: Exception,
                    severity: SeverityLevel = SeverityLevel.MEDIUM,
                    category: ErrorCategory = ErrorCategory.BUSINESS_LOGIC,
                    context: Dict[str, Any] = None,
                    user_id: str = None,
                    correlation_id: str = None) -> str:
        """
        Handle an error with comprehensive tracking and alerting.
        
        Returns:
            Error ID for tracking and correlation
        """
        # Generate IDs
        error_id = self._generate_error_id(exception, context)
        correlation_id = correlation_id or self._generate_correlation_id()
        
        # Create metadata
        metadata = ErrorMetadata(
            error_id=error_id,
            correlation_id=correlation_id,
            timestamp=datetime.now(),
            severity=severity,
            category=category,
            source_system=self.source_system,
            environment=self.environment,
            version=self.version,
            user_id=user_id
        )
        
        # Extract stack trace
        stack_trace = traceback.format_exception(
            type(exception), exception, exception.__traceback__
        )
        
        # Create error event
        error_event = ErrorEvent(
            metadata=metadata,
            exception_type=type(exception).__name__,
            exception_message=str(exception),
            stack_trace=stack_trace,
            context=context or {}
        )
        
        # Store error event
        self.error_events.append(error_event)
        
        # Add to aggregator
        self.aggregator.add_error(error_event)
        
        # Log the error
        self._log_error(error_event)
        
        # Check alert rules
        self._check_alert_rules(error_event)
        
        # Attempt recovery if strategy exists
        self._attempt_recovery(error_event)
        
        return error_id
    
    def _generate_error_id(self, exception: Exception, context: Dict[str, Any] = None) -> str:
        """Generate unique but deterministic error ID."""
        content = f"{type(exception).__name__}:{str(exception)}"
        if context:
            content += f":{json.dumps(context, sort_keys=True)}"
        
        return hashlib.md5(content.encode()).hexdigest()[:12]
    
    def _generate_correlation_id(self) -> str:
        """Generate correlation ID for request tracking."""
        return f"{int(time.time())}-{threading.current_thread().ident}"
    
    def _log_error(self, error_event: ErrorEvent):
        """Log error with structured information."""
        extra = {
            'correlation_id': error_event.metadata.correlation_id,
            'error_id': error_event.metadata.error_id,
            'severity': error_event.metadata.severity.value,
            'category': error_event.metadata.category.value,
            'user_id': error_event.metadata.user_id,
            'context': error_event.context
        }
        
        log_level = {
            SeverityLevel.LOW: logging.INFO,
            SeverityLevel.MEDIUM: logging.WARNING,
            SeverityLevel.HIGH: logging.ERROR,
            SeverityLevel.CRITICAL: logging.CRITICAL,
            SeverityLevel.EMERGENCY: logging.CRITICAL
        }.get(error_event.metadata.severity, logging.ERROR)
        
        self.logger.log(
            log_level,
            f"{error_event.exception_type}: {error_event.exception_message}",
            extra=extra
        )
    
    def _check_alert_rules(self, error_event: ErrorEvent):
        """Check if any alert rules match this error."""
        for rule in self.alert_rules:
            if rule.should_alert(error_event):
                self._send_alert(rule, error_event)
                rule.record_alert_sent()
    
    def _send_alert(self, rule: AlertRule, error_event: ErrorEvent):
        """Send alert through configured channels."""
        alert_message = self._format_alert_message(error_event)
        
        for channel in rule.channels:
            self._send_to_channel(channel, alert_message, error_event)
    
    def _format_alert_message(self, error_event: ErrorEvent) -> str:
        """Format alert message."""
        return (
            f"🚨 {error_event.metadata.severity.value.upper()} Error Alert\n"
            f"System: {error_event.metadata.source_system}\n"
            f"Error: {error_event.exception_type}: {error_event.exception_message}\n"
            f"Error ID: {error_event.metadata.error_id}\n"
            f"Correlation ID: {error_event.metadata.correlation_id}\n"
            f"Time: {error_event.metadata.timestamp}\n"
            f"User: {error_event.metadata.user_id or 'Unknown'}\n"
            f"Category: {error_event.metadata.category.value}"
        )
    
    def _send_to_channel(self, channel: AlertChannel, message: str, error_event: ErrorEvent):
        """Send alert to specific channel."""
        # In a real implementation, this would integrate with actual alerting systems
        print(f"[{channel.value.upper()}] {message}")
    
    def _attempt_recovery(self, error_event: ErrorEvent):
        """Attempt automatic recovery if strategy exists."""
        recovery_key = f"{error_event.exception_type}:{error_event.metadata.category.value}"
        
        if recovery_key in self.recovery_strategies:
            try:
                recovery_strategy = self.recovery_strategies[recovery_key]
                recovery_result = recovery_strategy(error_event)
                
                if recovery_result:
                    self.logger.info(
                        f"Recovery successful for error {error_event.metadata.error_id}",
                        extra={'correlation_id': error_event.metadata.correlation_id}
                    )
                    error_event.resolution_status = "auto_recovered"
                    error_event.resolution_notes = str(recovery_result)
                    
            except Exception as recovery_error:
                self.logger.error(
                    f"Recovery failed for error {error_event.metadata.error_id}: {recovery_error}",
                    extra={'correlation_id': error_event.metadata.correlation_id}
                )
    
    def add_alert_rule(self, rule: AlertRule):
        """Add alert rule to the system."""
        self.alert_rules.append(rule)
    
    def add_recovery_strategy(self, 
                            exception_type: str, 
                            category: ErrorCategory, 
                            strategy: Callable[[ErrorEvent], Any]):
        """Add automatic recovery strategy."""
        recovery_key = f"{exception_type}:{category.value}"
        self.recovery_strategies[recovery_key] = strategy
    
    def get_error_dashboard(self) -> Dict[str, Any]:
        """Get comprehensive error dashboard data."""
        # Recent errors
        recent_errors = sorted(
            self.error_events, 
            key=lambda x: x.metadata.timestamp, 
            reverse=True
        )[:20]
        
        # Error statistics
        total_errors = len(self.error_events)
        error_by_severity = defaultdict(int)
        error_by_category = defaultdict(int)
        error_by_type = defaultdict(int)
        
        for error in self.error_events:
            error_by_severity[error.metadata.severity.value] += 1
            error_by_category[error.metadata.category.value] += 1
            error_by_type[error.exception_type] += 1
        
        # Anomalies
        anomalies = self.aggregator.detect_anomalies()
        
        return {
            'summary': {
                'total_errors': total_errors,
                'errors_by_severity': dict(error_by_severity),
                'errors_by_category': dict(error_by_category),
                'errors_by_type': dict(error_by_type),
                'unresolved_errors': len([
                    e for e in self.error_events 
                    if e.resolution_status == 'unresolved'
                ])
            },
            'recent_errors': [
                {
                    'error_id': error.metadata.error_id,
                    'timestamp': error.metadata.timestamp.isoformat(),
                    'severity': error.metadata.severity.value,
                    'category': error.metadata.category.value,
                    'exception_type': error.exception_type,
                    'exception_message': error.exception_message[:100],
                    'user_id': error.metadata.user_id,
                    'resolution_status': error.resolution_status
                }
                for error in recent_errors
            ],
            'anomalies': anomalies,
            'system_health': {
                'error_rate_last_hour': len([
                    e for e in self.error_events
                    if e.metadata.timestamp > datetime.now() - timedelta(hours=1)
                ]),
                'critical_errors_last_24h': len([
                    e for e in self.error_events
                    if (e.metadata.severity in [SeverityLevel.CRITICAL, SeverityLevel.EMERGENCY] and
                        e.metadata.timestamp > datetime.now() - timedelta(days=1))
                ])
            }
        }

def demonstrate_enterprise_error_handling():
    """Demonstrate enterprise error handling system."""
    print("=== Enterprise Error Handling System ===\n")
    
    # Initialize error handler
    error_handler = EnterpriseErrorHandler(
        source_system="user_management_service",
        environment="production",
        version="2.1.3"
    )
    
    # Add alert rules
    critical_error_rule = AlertRule(
        name="critical_errors",
        condition=lambda e: e.metadata.severity in [SeverityLevel.CRITICAL, SeverityLevel.EMERGENCY],
        channels=[AlertChannel.EMAIL, AlertChannel.SLACK, AlertChannel.PAGERDUTY],
        throttle_minutes=5,
        max_alerts_per_hour=20
    )
    
    high_frequency_rule = AlertRule(
        name="high_frequency_errors",
        condition=lambda e: error_handler.aggregator.get_error_rate(
            f"{e.exception_type}:{e.metadata.category.value}"
        ) > 3.0,
        channels=[AlertChannel.SLACK],
        throttle_minutes=15,
        max_alerts_per_hour=5
    )
    
    error_handler.add_alert_rule(critical_error_rule)
    error_handler.add_alert_rule(high_frequency_rule)
    
    # Add recovery strategies
    def recover_database_connection(error_event: ErrorEvent):
        """Recovery strategy for database connection issues."""
        print(f"Attempting database reconnection for error {error_event.metadata.error_id}")
        # In real implementation, this would attempt actual recovery
        return "Database connection pool reset"
    
    error_handler.add_recovery_strategy(
        "ConnectionError",
        ErrorCategory.DATA_ACCESS,
        recover_database_connection
    )
    
    # Simulate various errors
    test_scenarios = [
        {
            'exception': ValueError("Invalid user ID format"),
            'severity': SeverityLevel.MEDIUM,
            'category': ErrorCategory.VALIDATION,
            'context': {'user_id': 'invalid_123', 'endpoint': '/api/users'},
            'user_id': 'user_456'
        },
        {
            'exception': ConnectionError("Database connection failed"),
            'severity': SeverityLevel.HIGH,
            'category': ErrorCategory.DATA_ACCESS,
            'context': {'database': 'users_db', 'query': 'SELECT * FROM users'},
            'user_id': 'user_789'
        },
        {
            'exception': PermissionError("Insufficient permissions"),
            'severity': SeverityLevel.MEDIUM,
            'category': ErrorCategory.AUTHORIZATION,
            'context': {'resource': '/admin/users', 'action': 'delete'},
            'user_id': 'user_123'
        },
        {
            'exception': RuntimeError("Critical system failure"),
            'severity': SeverityLevel.CRITICAL,
            'category': ErrorCategory.INFRASTRUCTURE,
            'context': {'component': 'message_queue', 'status': 'down'},
            'user_id': None
        }
    ]
    
    # Process test scenarios
    for i, scenario in enumerate(test_scenarios):
        print(f"--- Scenario {i+1}: {scenario['exception']} ---")
        
        error_id = error_handler.handle_error(
            exception=scenario['exception'],
            severity=scenario['severity'],
            category=scenario['category'],
            context=scenario['context'],
            user_id=scenario['user_id']
        )
        
        print(f"Error tracked with ID: {error_id}")
        
        # Simulate multiple occurrences for some errors
        if i == 1:  # Database connection error
            for _ in range(3):
                error_handler.handle_error(
                    exception=scenario['exception'],
                    severity=scenario['severity'],
                    category=scenario['category'],
                    context=scenario['context'],
                    user_id=f"user_{_ + 100}"
                )
        
        print()
    
    # Display dashboard
    print("--- Error Dashboard ---")
    dashboard = error_handler.get_error_dashboard()
    
    print(f"Total Errors: {dashboard['summary']['total_errors']}")
    print(f"Errors by Severity: {dashboard['summary']['errors_by_severity']}")
    print(f"Errors by Category: {dashboard['summary']['errors_by_category']}")
    print(f"Unresolved Errors: {dashboard['summary']['unresolved_errors']}")
    print(f"Error Rate (Last Hour): {dashboard['system_health']['error_rate_last_hour']}")
    print(f"Critical Errors (24h): {dashboard['system_health']['critical_errors_last_24h']}")
    
    if dashboard['anomalies']:
        print("\nDetected Anomalies:")
        for anomaly in dashboard['anomalies']:
            print(f"  - {anomaly['bucket_key']}: {anomaly['error_rate']:.1f} errors/min "
                  f"(Severity: {anomaly['severity']})")

if __name__ == "__main__":
    demonstrate_enterprise_error_handling()
```

---

## 🧪 Verification Tests

### Test Suite: Error Handling Fundamentals

```python
# File: tests/test_error_handling.py
"""
Comprehensive test suite for error handling implementations.

This test suite validates all error handling concepts and patterns
demonstrated in the lab exercises.

Author: Student Name
Date: 2025-08-06
Version: 1.0
"""

import pytest
import sys
import traceback
import time
import threading
from unittest.mock import Mock, patch, MagicMock
from datetime import datetime, timedelta
from typing import Any, Dict, List

# Import modules from exercises
sys.path.append('basic_exceptions')
sys.path.append('custom_exceptions')
sys.path.append('error_recovery')
sys.path.append('logging_systems')
sys.path.append('enterprise_patterns')

class TestBasicExceptionHandling:
    """Test basic exception handling patterns."""
    
    def test_try_except_finally_execution_order(self):
        """Test that try-except-finally blocks execute in correct order."""
        execution_order = []
        
        def test_function():
            execution_order.append("try")
            raise ValueError("Test error")
        
        try:
            test_function()
            execution_order.append("try_success")
        except ValueError:
            execution_order.append("except")
        else:
            execution_order.append("else")
        finally:
            execution_order.append("finally")
        
        expected_order = ["try", "except", "finally"]
        assert execution_order == expected_order
    
    def test_exception_hierarchy_handling(self):
        """Test that exception hierarchy is handled correctly."""
        def raise_specific_error():
            raise ValueError("Specific error")
        
        # Test catching by specific type
        with pytest.raises(ValueError):
            raise_specific_error()
        
        # Test catching by parent type
        try:
            raise_specific_error()
        except Exception as e:
            assert isinstance(e, ValueError)
            assert isinstance(e, Exception)
    
    def test_exception_chaining(self):
        """Test exception chaining with 'from' clause."""
        def inner_function():
            raise ValueError("Inner error")
        
        def outer_function():
            try:
                inner_function()
            except ValueError as e:
                raise RuntimeError("Outer error") from e
        
        with pytest.raises(RuntimeError) as exc_info:
            outer_function()
        
        # Verify exception chaining
        assert exc_info.value.__cause__ is not None
        assert isinstance(exc_info.value.__cause__, ValueError)
        assert str(exc_info.value.__cause__) == "Inner error"

class TestCustomExceptions:
    """Test custom exception implementations."""
    
    def test_custom_exception_creation(self):
        """Test creation and usage of custom exceptions."""
        from business_exceptions import BaseBusinessException, ErrorCode
        
        class TestException(BaseBusinessException):
            pass
        
        exc = TestException(
            "Test message",
            error_code=ErrorCode.BUSINESS_INVALID_OPERATION,
            context={'test_key': 'test_value'}
        )
        
        assert exc.message == "Test message"
        assert exc.error_code == ErrorCode.BUSINESS_INVALID_OPERATION
        assert exc.context['test_key'] == 'test_value'
        assert exc.timestamp is not None
    
    def test_exception_to_dict_conversion(self):
        """Test conversion of custom exceptions to dictionary."""
        from business_exceptions import ValidationError
        
        exc = ValidationError(
            'email',
            'invalid@email',
            'Must be valid email format'
        )
        
        exc_dict = exc.to_dict()
        
        assert 'exception_type' in exc_dict
        assert 'message' in exc_dict
        assert 'error_code' in exc_dict
        assert 'context' in exc_dict
        assert 'timestamp' in exc_dict
        
        assert exc_dict['exception_type'] == 'ValidationError'
        assert exc_dict['context']['field_name'] == 'email'
    
    def test_exception_factory(self):
        """Test exception factory pattern."""
        from business_exceptions import ExceptionFactory
        
        # Test authentication error creation
        auth_error = ExceptionFactory.create_authentication_error(
            'invalid_credentials',
            username='test_user'
        )
        
        assert auth_error.__class__.__name__ == 'InvalidCredentialsError'
        assert auth_error.context['username'] == 'test_user'

class TestErrorRecovery:
    """Test error recovery mechanisms."""
    
    def test_retry_mechanism_success_after_failures(self):
        """Test retry mechanism succeeds after initial failures."""
        from resilient_systems import RetryMechanism, RetryConfig, RetryStrategy
        
        call_count = 0
        
        def unreliable_function():
            nonlocal call_count
            call_count += 1
            if call_count < 3:
                raise ConnectionError("Service unavailable")
            return "Success"
        
        config = RetryConfig(
            max_attempts=5,
            strategy=RetryStrategy.FIXED_DELAY,
            base_delay=0.01,  # Fast for testing
            retry_on=(ConnectionError,)
        )
        
        retry_mechanism = RetryMechanism(config)
        result = retry_mechanism.execute_with_retry(unreliable_function)
        
        assert result == "Success"
        assert call_count == 3
    
    def test_retry_mechanism_exhaustion(self):
        """Test retry mechanism exhausts attempts on persistent failure."""
        from resilient_systems import RetryMechanism, RetryConfig
        
        def always_failing_function():
            raise ConnectionError("Persistent failure")
        
        config = RetryConfig(
            max_attempts=3,
            base_delay=0.01,
            retry_on=(ConnectionError,)
        )
        
        retry_mechanism = RetryMechanism(config)
        
        with pytest.raises(ConnectionError):
            retry_mechanism.execute_with_retry(always_failing_function)
        
        stats = retry_mechanism.get_statistics()
        assert stats['total_attempts'] == 3
        assert stats['successful_attempts'] == 0
    
    def test_circuit_breaker_state_transitions(self):
        """Test circuit breaker state transitions."""
        from resilient_systems import CircuitBreaker, CircuitBreakerConfig, CircuitState
        
        failure_count = 0
        
        def failing_service():
            nonlocal failure_count
            failure_count += 1
            if failure_count <= 5:
                raise RuntimeError("Service failure")
            return "Service recovered"
        
        config = CircuitBreakerConfig(
            failure_threshold=3,
            recovery_timeout=0.1,  # Fast for testing
            success_threshold=1
        )
        
        circuit_breaker = CircuitBreaker(config)
        
        # Test state progression: CLOSED -> OPEN -> HALF_OPEN -> CLOSED
        assert circuit_breaker.state == CircuitState.CLOSED
        
        # Trigger failures to open circuit
        for _ in range(3):
            with pytest.raises(RuntimeError):
                circuit_breaker.execute_with_circuit_breaker(failing_service)
        
        assert circuit_breaker.state == CircuitState.OPEN
        
        # Wait for recovery timeout
        time.sleep(0.15)
        
        # Next call should transition to HALF_OPEN and then succeed
        result = circuit_breaker.execute_with_circuit_breaker(failing_service)
        assert result == "Service recovered"
        assert circuit_breaker.state == CircuitState.CLOSED

class TestLoggingAndDebugging:
    """Test logging and debugging functionality."""
    
    def test_error_tracker_records_errors(self):
        """Test that error tracker properly records errors."""
        from advanced_logging import ErrorTracker
        
        tracker = ErrorTracker()
        
        # Create test exception
        try:
            raise ValueError("Test error")
        except ValueError as e:
            error_id = tracker.track_error(e, {'test_context': 'test_value'})
        
        assert error_id is not None
        assert len(tracker.errors) == 1
        
        error = tracker.errors[0]
        assert error.exception_type == 'ValueError'
        assert error.exception_message == 'Test error'
        assert error.additional_data['test_context'] == 'test_value'
    
    def test_performance_profiler_tracks_function_calls(self):
        """Test that performance profiler tracks function execution."""
        from advanced_logging import PerformanceProfiler
        
        profiler = PerformanceProfiler()
        
        @profiler.profile_function
        def test_function():
            time.sleep(0.01)  # Simulate work
            return "Test result"
        
        result = test_function()
        assert result == "Test result"
        
        report = profiler.get_performance_report()
        function_name = 'test_error_handling.test_function'
        
        assert function_name in report['function_stats']
        stats = report['function_stats'][function_name]
        assert stats['call_count'] == 1
        assert stats['success_count'] == 1
        assert stats['avg_time'] > 0.01
    
    def test_structured_logging_format(self):
        """Test structured logging format."""
        from advanced_logging import StructuredFormatter
        
        formatter = StructuredFormatter()
        
        # Create log record
        record = logging.LogRecord(
            name='test_logger',
            level=logging.ERROR,
            pathname='test.py',
            lineno=42,
            msg='Test error message',
            args=(),
            exc_info=None
        )
        
        formatted = formatter.format(record)
        
        # Should be valid JSON
        import json
        log_data = json.loads(formatted)
        
        assert log_data['level'] == 'ERROR'
        assert log_data['message'] == 'Test error message'
        assert log_data['line'] == 42
        assert 'timestamp' in log_data

class TestEnterprisePatterns:
    """Test enterprise error handling patterns."""
    
    def test_enterprise_error_handler_initialization(self):
        """Test enterprise error handler initialization."""
        from error_handling_framework import EnterpriseErrorHandler, SeverityLevel, ErrorCategory
        
        handler = EnterpriseErrorHandler(
            source_system="test_system",
            environment="test",
            version="1.0.0"
        )
        
        assert handler.source_system == "test_system"
        assert handler.environment == "test"
        assert handler.version == "1.0.0"
        assert len(handler.error_events) == 0
    
    def test_error_event_creation(self):
        """Test error event creation and tracking."""
        from error_handling_framework import EnterpriseErrorHandler, SeverityLevel, ErrorCategory
        
        handler = EnterpriseErrorHandler("test_system")
        
        error_id = handler.handle_error(
            exception=ValueError("Test error"),
            severity=SeverityLevel.HIGH,
            category=ErrorCategory.VALIDATION,
            context={'field': 'test_field'},
            user_id='test_user'
        )
        
        assert error_id is not None
        assert len(handler.error_events) == 1
        
        error_event = handler.error_events[0]
        assert error_event.metadata.error_id == error_id
        assert error_event.metadata.severity == SeverityLevel.HIGH
        assert error_event.metadata.category == ErrorCategory.VALIDATION
        assert error_event.metadata.user_id == 'test_user'
        assert error_event.context['field'] == 'test_field'
    
    def test_alert_rule_conditions(self):
        """Test alert rule condition evaluation."""
        from error_handling_framework import AlertRule, AlertChannel, SeverityLevel
        
        # Create rule for critical errors
        rule = AlertRule(
            name="critical_alerts",
            condition=lambda e: e.metadata.severity == SeverityLevel.CRITICAL,
            channels=[AlertChannel.EMAIL],
            throttle_minutes=1,
            max_alerts_per_hour=5
        )
        
        # Create mock error events
        from error_handling_framework import ErrorEvent, ErrorMetadata, ErrorCategory
        
        critical_error = ErrorEvent(
            metadata=ErrorMetadata(
                error_id="test_id",
                correlation_id="test_correlation",
                timestamp=datetime.now(),
                severity=SeverityLevel.CRITICAL,
                category=ErrorCategory.BUSINESS_LOGIC,
                source_system="test",
                environment="test",
                version="1.0.0"
            ),
            exception_type="CriticalError",
            exception_message="Critical failure",
            stack_trace=[],
            context={}
        )
        
        medium_error = ErrorEvent(
            metadata=ErrorMetadata(
                error_id="test_id_2",
                correlation_id="test_correlation_2",
                timestamp=datetime.now(),
                severity=SeverityLevel.MEDIUM,
                category=ErrorCategory.BUSINESS_LOGIC,
                source_system="test",
                environment="test",
                version="1.0.0"
            ),
            exception_type="MediumError",
            exception_message="Medium failure",
            stack_trace=[],
            context={}
        )
        
        # Test rule conditions
        assert rule.should_alert(critical_error) == True
        assert rule.should_alert(medium_error) == False
    
    def test_error_aggregation(self):
        """Test error aggregation and pattern detection."""
        from error_handling_framework import ErrorAggregator, ErrorEvent, ErrorMetadata, ErrorCategory, SeverityLevel
        
        aggregator = ErrorAggregator(window_minutes=60)
        
        # Create multiple similar errors
        for i in range(5):
            error_event = ErrorEvent(
                metadata=ErrorMetadata(
                    error_id=f"test_id_{i}",
                    correlation_id=f"test_correlation_{i}",
                    timestamp=datetime.now(),
                    severity=SeverityLevel.MEDIUM,
                    category=ErrorCategory.DATA_ACCESS,
                    source_system="test",
                    environment="test",
                    version="1.0.0"
                ),
                exception_type="ConnectionError",
                exception_message="Database connection failed",
                stack_trace=[],
                context={'database': 'users_db'}
            )
            aggregator.add_error(error_event)
        
        # Test aggregation
        bucket_key = "ConnectionError:data_access"
        error_rate = aggregator.get_error_rate(bucket_key)
        
        assert error_rate > 0
        assert bucket_key in aggregator.patterns
        assert aggregator.patterns[bucket_key]['count'] == 5

# Integration tests
class TestIntegratedErrorHandling:
    """Test integrated error handling scenarios."""
    
    def test_end_to_end_error_handling_flow(self):
        """Test complete error handling flow from exception to recovery."""
        from error_handling_framework import EnterpriseErrorHandler, SeverityLevel, ErrorCategory, AlertRule, AlertChannel
        
        # Setup handler with recovery strategy
        handler = EnterpriseErrorHandler("integration_test_system")
        
        # Add alert rule
        alert_rule = AlertRule(
            name="test_alerts",
            condition=lambda e: e.metadata.severity == SeverityLevel.HIGH,
            channels=[AlertChannel.LOG_ONLY],
            throttle_minutes=1
        )
        handler.add_alert_rule(alert_rule)
        
        # Add recovery strategy
        recovery_called = False
        
        def test_recovery_strategy(error_event):
            nonlocal recovery_called
            recovery_called = True
            return "Recovery successful"
        
        handler.add_recovery_strategy(
            "ConnectionError",
            ErrorCategory.DATA_ACCESS,
            test_recovery_strategy
        )
        
        # Trigger error
        error_id = handler.handle_error(
            exception=ConnectionError("Database connection failed"),
            severity=SeverityLevel.HIGH,
            category=ErrorCategory.DATA_ACCESS,
            context={'database': 'test_db'},
            user_id='test_user'
        )
        
        # Verify end-to-end flow
        assert error_id is not None
        assert len(handler.error_events) == 1
        assert recovery_called == True
        
        error_event = handler.error_events[0]
        assert error_event.resolution_status == "auto_recovered"
        assert error_event.resolution_notes == "Recovery successful"

def run_verification_tests():
    """Run all verification tests."""
    print("Running Error Handling Verification Tests...\n")
    
    # Run pytest programmatically
    pytest_args = [
        __file__,
        '-v',
        '--tb=short',
        '--color=yes'
    ]
    
    result = pytest.main(pytest_args)
    
    if result == 0:
        print("\n✅ All verification tests passed!")
        print("Error handling implementation is working correctly.")
    else:
        print("\n❌ Some tests failed!")
        print("Please review the implementation and fix any issues.")
    
    return result == 0

---

## 🎯 Advanced Challenge: Enterprise Error Management System

### Challenge Overview
**Objective**: Build a comprehensive enterprise-grade error management system for a fictional e-commerce platform
**Time Estimate**: 2-3 hours
**Difficulty**: Expert Level

### Business Scenario
You are the Senior Software Engineer at "TechMart," a rapidly growing e-commerce platform. The platform has been experiencing various issues:

1. **Customer Impact**: Users are experiencing checkout failures, payment issues, and inventory problems
2. **Operations Impact**: Support team is overwhelmed with unclear error reports
3. **Business Impact**: Revenue loss due to failed transactions and poor user experience
4. **Technical Debt**: Multiple services with inconsistent error handling approaches

Your task is to design and implement a unified enterprise error management system that will:
- Provide consistent error handling across all services
- Enable rapid issue identification and resolution
- Reduce customer-facing errors through proactive monitoring
- Support business continuity through automated recovery

### System Requirements

#### Core Services to Implement:
1. **User Service**: User authentication, profile management
2. **Product Service**: Product catalog, inventory management
3. **Order Service**: Order processing, workflow management
4. **Payment Service**: Payment processing, transaction handling
5. **Notification Service**: Email, SMS, push notifications

#### Error Management Requirements:
1. **Unified Error Taxonomy**: Consistent error categorization across services
2. **Real-time Monitoring**: Live error tracking and alerting
3. **Automated Recovery**: Intelligent error recovery strategies
4. **Business Intelligence**: Error analytics for business decision making
5. **Customer Experience**: User-friendly error messages and graceful degradation

### Implementation Challenge

```python
# File: enterprise_challenge/techmart_error_system.py
"""
TechMart Enterprise Error Management System

A comprehensive error management system for e-commerce platform
demonstrating advanced error handling patterns and enterprise practices.

Author: Student Name
Date: 2025-08-06
Version: 1.0
"""

import asyncio
import logging
import time
import uuid
import json
import threading
from typing import Any, Dict, List, Optional, Callable, Union
from datetime import datetime, timedelta
from dataclasses import dataclass, field, asdict
from enum import Enum
from collections import defaultdict, deque
from functools import wraps
from abc import ABC, abstractmethod
import random

# === CORE ERROR MANAGEMENT FRAMEWORK ===

class BusinessImpact(Enum):
    """Business impact levels for errors."""
    NONE = "none"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class ServiceType(Enum):
    """Types of services in the platform."""
    USER_SERVICE = "user_service"
    PRODUCT_SERVICE = "product_service"
    ORDER_SERVICE = "order_service"
    PAYMENT_SERVICE = "payment_service"
    NOTIFICATION_SERVICE = "notification_service"
    EXTERNAL_API = "external_api"

class ErrorSeverity(Enum):
    """Error severity levels."""
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    CRITICAL = "critical"
    EMERGENCY = "emergency"

class ErrorCategory(Enum):
    """Business-oriented error categories."""
    AUTHENTICATION = "authentication"
    AUTHORIZATION = "authorization"
    VALIDATION = "validation"
    BUSINESS_RULE = "business_rule"
    DATA_INTEGRITY = "data_integrity"
    EXTERNAL_DEPENDENCY = "external_dependency"
    PERFORMANCE = "performance"
    SECURITY = "security"
    INFRASTRUCTURE = "infrastructure"

@dataclass
class CustomerImpact:
    """Customer impact assessment for errors."""
    affected_customers: int = 0
    revenue_impact: float = 0.0
    feature_degradation: List[str] = field(default_factory=list)
    user_experience_score: float = 10.0  # 1-10 scale
    escalation_required: bool = False

@dataclass
class TechMartErrorContext:
    """Comprehensive error context for TechMart platform."""
    error_id: str
    service_type: ServiceType
    severity: ErrorSeverity
    category: ErrorCategory
    business_impact: BusinessImpact
    customer_impact: CustomerImpact
    timestamp: datetime
    correlation_id: str
    user_id: Optional[str] = None
    session_id: Optional[str] = None
    order_id: Optional[str] = None
    product_id: Optional[str] = None
    transaction_id: Optional[str] = None
    api_endpoint: Optional[str] = None
    request_data: Dict[str, Any] = field(default_factory=dict)
    environment: str = "production"
    version: str = "1.0.0"
    
class TechMartException(Exception):
    """Base exception for TechMart platform."""
    
    def __init__(self, 
                 message: str,
                 error_context: TechMartErrorContext,
                 recovery_suggestions: List[str] = None,
                 user_message: str = None):
        super().__init__(message)
        self.message = message
        self.context = error_context
        self.recovery_suggestions = recovery_suggestions or []
        self.user_message = user_message or self._generate_user_message()
        self.timestamp = datetime.now()
    
    def _generate_user_message(self) -> str:
        """Generate user-friendly error message."""
        if self.context.category == ErrorCategory.AUTHENTICATION:
            return "Please check your login credentials and try again."
        elif self.context.category == ErrorCategory.VALIDATION:
            return "Please check your input and try again."
        elif self.context.category == ErrorCategory.EXTERNAL_DEPENDENCY:
            return "We're experiencing technical difficulties. Please try again in a few moments."
        else:
            return "Something went wrong. Our team has been notified and will resolve this shortly."
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert exception to dictionary for API responses."""
        return {
            'error_id': self.context.error_id,
            'error_code': f"{self.context.service_type.value}_{self.context.category.value}_{type(self).__name__}",
            'message': self.user_message,
            'timestamp': self.timestamp.isoformat(),
            'correlation_id': self.context.correlation_id,
            'recovery_suggestions': self.recovery_suggestions
        }

# === SERVICE-SPECIFIC EXCEPTIONS ===

class UserServiceException(TechMartException):
    """User service specific exceptions."""
    pass

class InvalidCredentialsError(UserServiceException):
    """Raised when user credentials are invalid."""
    
    def __init__(self, username: str, context: TechMartErrorContext):
        context.customer_impact = CustomerImpact(
            affected_customers=1,
            user_experience_score=3.0,
            feature_degradation=["authentication"]
        )
        super().__init__(
            f"Invalid credentials for user: {username}",
            context,
            recovery_suggestions=[
                "Verify username and password",
                "Use 'Forgot Password' feature",
                "Contact customer support"
            ],
            user_message="Invalid username or password. Please try again."
        )

class AccountLockedError(UserServiceException):
    """Raised when user account is locked."""
    
    def __init__(self, username: str, context: TechMartErrorContext):
        context.customer_impact = CustomerImpact(
            affected_customers=1,
            user_experience_score=2.0,
            feature_degradation=["authentication", "account_access"],
            escalation_required=True
        )
        super().__init__(
            f"Account locked for user: {username}",
            context,
            recovery_suggestions=[
                "Wait for automatic unlock",
                "Contact customer support",
                "Verify account via email"
            ],
            user_message="Your account has been temporarily locked for security reasons."
        )

class ProductServiceException(TechMartException):
    """Product service specific exceptions."""
    pass

class ProductNotFoundError(ProductServiceException):
    """Raised when a product is not found."""
    
    def __init__(self, product_id: str, context: TechMartErrorContext):
        context.customer_impact = CustomerImpact(
            affected_customers=1,
            user_experience_score=6.0,
            feature_degradation=["product_view", "purchase"]
        )
        super().__init__(
            f"Product {product_id} not found",
            context,
            recovery_suggestions=[
                "Check product ID",
                "Search for similar products",
                "Browse product categories"
            ],
            user_message="The product you're looking for is not available."
        )

class InsufficientStockError(ProductServiceException):
    """Raised when there's insufficient stock."""
    
    def __init__(self, product_id: str, requested: int, available: int, context: TechMartErrorContext):
        context.customer_impact = CustomerImpact(
            affected_customers=1,
            revenue_impact=estimated_revenue_loss(product_id, requested - available),
            user_experience_score=5.0,
            feature_degradation=["purchase"]
        )
        super().__init__(
            f"Insufficient stock for product {product_id}. Requested: {requested}, Available: {available}",
            context,
            recovery_suggestions=[
                f"Reduce quantity to {available}",
                "Add to wishlist for restock notification",
                "Find similar products"
            ],
            user_message=f"Only {available} items available. Please adjust your quantity."
        )

class OrderServiceException(TechMartException):
    """Order service specific exceptions."""
    pass

class InvalidOrderStateError(OrderServiceException):
    """Raised when order operation is invalid for current state."""
    
    def __init__(self, order_id: str, current_state: str, required_state: str, context: TechMartErrorContext):
        context.customer_impact = CustomerImpact(
            affected_customers=1,
            user_experience_score=4.0,
            feature_degradation=["order_management"]
        )
        super().__init__(
            f"Order {order_id} is in state '{current_state}', but '{required_state}' is required",
            context,
            recovery_suggestions=[
                "Check order status",
                "Contact customer support",
                "Refresh the page"
            ],
            user_message="This action cannot be performed on your order at this time."
        )

class PaymentServiceException(TechMartException):
    """Payment service specific exceptions."""
    pass

class PaymentDeclinedError(PaymentServiceException):
    """Raised when payment is declined."""
    
    def __init__(self, transaction_id: str, reason: str, context: TechMartErrorContext):
        context.customer_impact = CustomerImpact(
            affected_customers=1,
            revenue_impact=estimate_cart_value(context.request_data),
            user_experience_score=3.0,
            feature_degradation=["checkout", "payment"],
            escalation_required=True
        )
        super().__init__(
            f"Payment declined for transaction {transaction_id}: {reason}",
            context,
            recovery_suggestions=[
                "Try a different payment method",
                "Check with your bank",
                "Verify payment details",
                "Contact customer support"
            ],
            user_message="Your payment could not be processed. Please try a different payment method."
        )

# === UTILITY FUNCTIONS ===

def estimated_revenue_loss(product_id: str, quantity: int) -> float:
    """Estimate revenue loss for business impact calculation."""
    # Simplified calculation - in real system, would query product prices
    average_price = 50.0  # Mock average price
    return average_price * quantity

def estimate_cart_value(request_data: Dict[str, Any]) -> float:
    """Estimate cart value from request data."""
    # Simplified calculation
    return request_data.get('cart_value', 0.0)

# === ERROR MANAGEMENT SYSTEM ===

class ErrorRecoveryStrategy(ABC):
    """Abstract base class for error recovery strategies."""
    
    @abstractmethod
    def can_recover(self, error: TechMartException) -> bool:
        """Check if this strategy can recover from the error."""
        pass
    
    @abstractmethod
    def recover(self, error: TechMartException) -> Any:
        """Attempt to recover from the error."""
        pass

class RetryStrategy(ErrorRecoveryStrategy):
    """Retry-based recovery strategy."""
    
    def __init__(self, max_attempts: int = 3, delay: float = 1.0):
        self.max_attempts = max_attempts
        self.delay = delay
    
    def can_recover(self, error: TechMartException) -> bool:
        """Check if error is recoverable through retry."""
        recoverable_categories = [
            ErrorCategory.EXTERNAL_DEPENDENCY,
            ErrorCategory.INFRASTRUCTURE
        ]
        return error.context.category in recoverable_categories
    
    def recover(self, error: TechMartException) -> Any:
        """Attempt recovery through retry."""
        print(f"Attempting retry recovery for error {error.context.error_id}")
        # In real implementation, would retry the original operation
        return f"Retry recovery attempted for {error.context.error_id}"

class FallbackStrategy(ErrorRecoveryStrategy):
    """Fallback service recovery strategy."""
    
    def can_recover(self, error: TechMartException) -> bool:
        """Check if fallback is available."""
        return error.context.category == ErrorCategory.EXTERNAL_DEPENDENCY
    
    def recover(self, error: TechMartException) -> Any:
        """Use fallback service."""
        print(f"Using fallback service for error {error.context.error_id}")
        return f"Fallback service used for {error.context.error_id}"

class BusinessContinuityManager:
    """Manages business continuity and service degradation."""
    
    def __init__(self):
        self.degraded_services = set()
        self.service_health = defaultdict(lambda: 100.0)  # 0-100 health score
    
    def assess_service_health(self, service_type: ServiceType, error: TechMartException):
        """Assess and update service health based on errors."""
        # Reduce health based on error severity
        impact = {
            ErrorSeverity.INFO: 0,
            ErrorSeverity.WARNING: 5,
            ErrorSeverity.ERROR: 15,
            ErrorSeverity.CRITICAL: 30,
            ErrorSeverity.EMERGENCY: 50
        }
        
        reduction = impact.get(error.context.severity, 10)
        self.service_health[service_type] -= reduction
        
        # Ensure health doesn't go below 0
        self.service_health[service_type] = max(0, self.service_health[service_type])
        
        # Check if service should be degraded
        if self.service_health[service_type] < 50:
            self.degraded_services.add(service_type)
            print(f"⚠️ Service {service_type.value} is degraded (health: {self.service_health[service_type]:.1f}%)")
    
    def get_service_status(self) -> Dict[str, Any]:
        """Get current service status."""
        return {
            'healthy_services': [
                service.value for service, health in self.service_health.items()
                if health >= 80
            ],
            'degraded_services': [
                service.value for service in self.degraded_services
            ],
            'service_health': {
                service.value: health for service, health in self.service_health.items()
            }
        }

class TechMartErrorManager:
    """Central error management system for TechMart platform."""
    
    def __init__(self):
        self.errors = []
        self.recovery_strategies = []
        self.business_continuity = BusinessContinuityManager()
        self.alert_handlers = []
        self.metrics = defaultdict(int)
        
        # Initialize recovery strategies
        self.recovery_strategies.extend([
            RetryStrategy(),
            FallbackStrategy()
        ])
        
        # Setup logging
        self.logger = logging.getLogger('TechMartErrorManager')
        self._setup_logging()
    
    def _setup_logging(self):
        """Setup comprehensive logging."""
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - [%(correlation_id)s] - %(message)s'
        )
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)
        self.logger.setLevel(logging.INFO)
    
    def handle_error(self, error: TechMartException) -> Dict[str, Any]:
        """Handle error with comprehensive processing."""
        # Store error
        self.errors.append(error)
        
        # Update metrics
        self._update_metrics(error)
        
        # Log error
        self._log_error(error)
        
        # Assess business impact
        self.business_continuity.assess_service_health(error.context.service_type, error)
        
        # Attempt recovery
        recovery_result = self._attempt_recovery(error)
        
        # Send alerts if needed
        self._check_alerting(error)
        
        # Return response
        response = error.to_dict()
        if recovery_result:
            response['recovery_attempted'] = True
            response['recovery_result'] = recovery_result
        
        return response
    
    def _update_metrics(self, error: TechMartException):
        """Update error metrics for analytics."""
        self.metrics['total_errors'] += 1
        self.metrics[f'errors_by_service_{error.context.service_type.value}'] += 1
        self.metrics[f'errors_by_severity_{error.context.severity.value}'] += 1
        self.metrics[f'errors_by_category_{error.context.category.value}'] += 1
        
        # Business impact metrics
        if error.context.business_impact == BusinessImpact.CRITICAL:
            self.metrics['critical_business_impact'] += 1
        
        if error.context.customer_impact.revenue_impact > 0:
            self.metrics['revenue_impacting_errors'] += 1
    
    def _log_error(self, error: TechMartException):
        """Log error with structured information."""
        extra = {
            'correlation_id': error.context.correlation_id,
            'error_id': error.context.error_id,
            'service_type': error.context.service_type.value,
            'severity': error.context.severity.value,
            'category': error.context.category.value,
            'business_impact': error.context.business_impact.value,
            'user_id': error.context.user_id,
            'revenue_impact': error.context.customer_impact.revenue_impact
        }
        
        log_level = {
            ErrorSeverity.INFO: logging.INFO,
            ErrorSeverity.WARNING: logging.WARNING,
            ErrorSeverity.ERROR: logging.ERROR,
            ErrorSeverity.CRITICAL: logging.CRITICAL,
            ErrorSeverity.EMERGENCY: logging.CRITICAL
        }.get(error.context.severity, logging.ERROR)
        
        self.logger.log(
            log_level,
            f"{type(error).__name__}: {error.message}",
            extra=extra
        )
    
    def _attempt_recovery(self, error: TechMartException) -> Optional[str]:
        """Attempt automatic recovery using available strategies."""
        for strategy in self.recovery_strategies:
            if strategy.can_recover(error):
                try:
                    result = strategy.recover(error)
                    self.logger.info(f"Recovery successful for error {error.context.error_id}")
                    return result
                except Exception as recovery_error:
                    self.logger.error(f"Recovery failed for error {error.context.error_id}: {recovery_error}")
        
        return None
    
    def _check_alerting(self, error: TechMartException):
        """Check if alerts should be sent."""
        # Critical errors always trigger alerts
        if error.context.severity in [ErrorSeverity.CRITICAL, ErrorSeverity.EMERGENCY]:
            self._send_alert(error, "Critical error detected")
        
        # High business impact triggers alerts
        if error.context.business_impact == BusinessImpact.CRITICAL:
            self._send_alert(error, "Critical business impact detected")
        
        # Revenue impact above threshold triggers alerts
        if error.context.customer_impact.revenue_impact > 1000:
            self._send_alert(error, f"High revenue impact: ${error.context.customer_impact.revenue_impact}")
    
    def _send_alert(self, error: TechMartException, reason: str):
        """Send alert for error."""
        alert_message = (
            f"🚨 TechMart Alert: {reason}\n"
            f"Service: {error.context.service_type.value}\n"
            f"Error: {type(error).__name__}\n"
            f"Impact: {error.context.business_impact.value}\n"
            f"Revenue Impact: ${error.context.customer_impact.revenue_impact}\n"
            f"Error ID: {error.context.error_id}"
        )
        
        print(alert_message)
        # In real implementation, would send to actual alerting systems
    
    def get_dashboard_data(self) -> Dict[str, Any]:
        """Get comprehensive dashboard data."""
        # Calculate error rates
        total_errors = len(self.errors)
        recent_errors = [e for e in self.errors if e.timestamp > datetime.now() - timedelta(hours=1)]
        
        # Group errors by various dimensions
        errors_by_service = defaultdict(int)
        errors_by_category = defaultdict(int)
        revenue_impact_total = 0
        
        for error in self.errors:
            errors_by_service[error.context.service_type.value] += 1
            errors_by_category[error.context.category.value] += 1
            revenue_impact_total += error.context.customer_impact.revenue_impact
        
        return {
            'summary': {
                'total_errors': total_errors,
                'errors_last_hour': len(recent_errors),
                'total_revenue_impact': revenue_impact_total,
                'critical_errors': len([e for e in self.errors if e.context.severity == ErrorSeverity.CRITICAL])
            },
            'service_health': self.business_continuity.get_service_status(),
            'error_breakdown': {
                'by_service': dict(errors_by_service),
                'by_category': dict(errors_by_category)
            },
            'metrics': dict(self.metrics),
            'recent_errors': [
                {
                    'error_id': error.context.error_id,
                    'service': error.context.service_type.value,
                    'category': error.context.category.value,
                    'severity': error.context.severity.value,
                    'message': error.user_message,
                    'timestamp': error.timestamp.isoformat(),
                    'revenue_impact': error.context.customer_impact.revenue_impact
                }
                for error in sorted(recent_errors, key=lambda x: x.timestamp, reverse=True)[:10]
            ]
        }

# === SIMULATION AND DEMONSTRATION ===

class TechMartSimulator:
    """Simulates TechMart platform operations to demonstrate error handling."""
    
    def __init__(self):
        self.error_manager = TechMartErrorManager()
        self.simulation_data = {
            'users': ['user_001', 'user_002', 'user_003', 'user_004', 'user_005'],
            'products': ['prod_001', 'prod_002', 'prod_003', 'prod_004'],
            'orders': ['order_001', 'order_002', 'order_003']
        }
    
    def simulate_user_service_errors(self):
        """Simulate user service errors."""
        print("🔐 Simulating User Service Operations...")
        
        # Invalid credentials
        context = TechMartErrorContext(
            error_id=str(uuid.uuid4())[:8],
            service_type=ServiceType.USER_SERVICE,
            severity=ErrorSeverity.WARNING,
            category=ErrorCategory.AUTHENTICATION,
            business_impact=BusinessImpact.LOW,
            customer_impact=CustomerImpact(),
            timestamp=datetime.now(),
            correlation_id=str(uuid.uuid4())[:8],
            user_id='user_001',
            api_endpoint='/api/auth/login'
        )
        
        error = InvalidCredentialsError('user_001', context)
        response = self.error_manager.handle_error(error)
        print(f"Response: {response['message']}")
        
        # Account locked
        context = TechMartErrorContext(
            error_id=str(uuid.uuid4())[:8],
            service_type=ServiceType.USER_SERVICE,
            severity=ErrorSeverity.ERROR,
            category=ErrorCategory.SECURITY,
            business_impact=BusinessImpact.MEDIUM,
            customer_impact=CustomerImpact(),
            timestamp=datetime.now(),
            correlation_id=str(uuid.uuid4())[:8],
            user_id='user_002',
            api_endpoint='/api/auth/login'
        )
        
        error = AccountLockedError('user_002', context)
        response = self.error_manager.handle_error(error)
        print(f"Response: {response['message']}")
    
    def simulate_product_service_errors(self):
        """Simulate product service errors."""
        print("\n📦 Simulating Product Service Operations...")
        
        # Product not found
        context = TechMartErrorContext(
            error_id=str(uuid.uuid4())[:8],
            service_type=ServiceType.PRODUCT_SERVICE,
            severity=ErrorSeverity.WARNING,
            category=ErrorCategory.VALIDATION,
            business_impact=BusinessImpact.LOW,
            customer_impact=CustomerImpact(),
            timestamp=datetime.now(),
            correlation_id=str(uuid.uuid4())[:8],
            user_id='user_003',
            product_id='invalid_product',
            api_endpoint='/api/products/invalid_product'
        )
        
        error = ProductNotFoundError('invalid_product', context)
        response = self.error_manager.handle_error(error)
        print(f"Response: {response['message']}")
        
        # Insufficient stock
        context = TechMartErrorContext(
            error_id=str(uuid.uuid4())[:8],
            service_type=ServiceType.PRODUCT_SERVICE,
            severity=ErrorSeverity.ERROR,
            category=ErrorCategory.BUSINESS_RULE,
            business_impact=BusinessImpact.MEDIUM,
            customer_impact=CustomerImpact(),
            timestamp=datetime.now(),
            correlation_id=str(uuid.uuid4())[:8],
            user_id='user_004',
            product_id='prod_001',
            api_endpoint='/api/cart/add',
            request_data={'product_id': 'prod_001', 'quantity': 10}
        )
        
        error = InsufficientStockError('prod_001', 10, 3, context)
        response = self.error_manager.handle_error(error)
        print(f"Response: {response['message']}")
    
    def simulate_payment_service_errors(self):
        """Simulate payment service errors."""
        print("\n💳 Simulating Payment Service Operations...")
        
        # Payment declined
        context = TechMartErrorContext(
            error_id=str(uuid.uuid4())[:8],
            service_type=ServiceType.PAYMENT_SERVICE,
            severity=ErrorSeverity.CRITICAL,
            category=ErrorCategory.EXTERNAL_DEPENDENCY,
            business_impact=BusinessImpact.HIGH,
            customer_impact=CustomerImpact(),
            timestamp=datetime.now(),
            correlation_id=str(uuid.uuid4())[:8],
            user_id='user_005',
            transaction_id='txn_001',
            api_endpoint='/api/payments/process',
            request_data={'cart_value': 299.99, 'payment_method': 'credit_card'}
        )
        
        error = PaymentDeclinedError('txn_001', 'Insufficient funds', context)
        response = self.error_manager.handle_error(error)
        print(f"Response: {response['message']}")
        if 'recovery_attempted' in response:
            print(f"Recovery: {response['recovery_result']}")
    
    def simulate_high_frequency_errors(self):
        """Simulate high frequency errors to test alerting."""
        print("\n⚡ Simulating High Frequency Errors...")
        
        # Multiple payment failures
        for i in range(5):
            context = TechMartErrorContext(
                error_id=str(uuid.uuid4())[:8],
                service_type=ServiceType.PAYMENT_SERVICE,
                severity=ErrorSeverity.ERROR,
                category=ErrorCategory.EXTERNAL_DEPENDENCY,
                business_impact=BusinessImpact.HIGH,
                customer_impact=CustomerImpact(),
                timestamp=datetime.now(),
                correlation_id=str(uuid.uuid4())[:8],
                user_id=f'user_{i+10}',
                transaction_id=f'txn_{i+10}',
                api_endpoint='/api/payments/process',
                request_data={'cart_value': 150.0 + i*50, 'payment_method': 'credit_card'}
            )
            
            error = PaymentDeclinedError(f'txn_{i+10}', 'Payment gateway timeout', context)
            self.error_manager.handle_error(error)
    
    def run_simulation(self):
        """Run complete error simulation."""
        print("🚀 Starting TechMart Error Management System Simulation\n")
        print("=" * 60)
        
        # Run various error scenarios
        self.simulate_user_service_errors()
        self.simulate_product_service_errors()
        self.simulate_payment_service_errors()
        self.simulate_high_frequency_errors()
        
        # Display comprehensive dashboard
        print("\n" + "=" * 60)
        print("📊 TechMart Error Management Dashboard")
        print("=" * 60)
        
        dashboard = self.error_manager.get_dashboard_data()
        
        # Summary
        summary = dashboard['summary']
        print(f"📈 Summary:")
        print(f"  Total Errors: {summary['total_errors']}")
        print(f"  Errors (Last Hour): {summary['errors_last_hour']}")
        print(f"  Revenue Impact: ${summary['total_revenue_impact']:.2f}")
        print(f"  Critical Errors: {summary['critical_errors']}")
        
        # Service Health
        print(f"\n🏥 Service Health:")
        service_health = dashboard['service_health']
        for service, health in service_health['service_health'].items():
            status = "🟢" if health >= 80 else "🟡" if health >= 50 else "🔴"
            print(f"  {status} {service}: {health:.1f}%")
        
        # Error Breakdown
        print(f"\n📊 Error Breakdown:")
        print(f"  By Service: {dashboard['error_breakdown']['by_service']}")
        print(f"  By Category: {dashboard['error_breakdown']['by_category']}")
        
        # Recent Errors
        print(f"\n🕐 Recent Errors:")
        for error in dashboard['recent_errors'][:5]:
            print(f"  [{error['severity'].upper()}] {error['service']}: {error['message']}")
            if error['revenue_impact'] > 0:
                print(f"    💰 Revenue Impact: ${error['revenue_impact']:.2f}")
        
        print("\n" + "=" * 60)
        print("✅ Simulation Complete - Error Management System Demonstrated")

def main():
    """Main function to run the challenge."""
    simulator = TechMartSimulator()
    simulator.run_simulation()

if __name__ == "__main__":
    main()
```

### Challenge Tasks

#### Task 1: System Architecture (30 minutes)
Design and implement the core error management framework with:
- [ ] Complete the exception hierarchy for all 5 services
- [ ] Implement business impact assessment algorithms
- [ ] Create service health monitoring system
- [ ] Design error correlation and pattern detection

#### Task 2: Advanced Recovery Strategies (45 minutes)
Implement sophisticated recovery mechanisms:
- [ ] Circuit breaker pattern for external services
- [ ] Intelligent retry strategies with exponential backoff
- [ ] Fallback service implementations
- [ ] Graceful degradation mechanisms

#### Task 3: Business Intelligence (30 minutes)
Create analytics and reporting capabilities:
- [ ] Real-time error rate monitoring
- [ ] Revenue impact calculation and tracking
- [ ] Customer experience scoring
- [ ] Predictive alerting based on error patterns

#### Task 4: Customer Experience (30 minutes)
Enhance user-facing error handling:
- [ ] Context-aware error messages
- [ ] Recovery suggestion engine
- [ ] Progressive error disclosure
- [ ] Error feedback collection system

#### Task 5: Enterprise Integration (45 minutes)
Implement enterprise-grade features:
- [ ] Multi-tenant error isolation
- [ ] Compliance and audit logging
- [ ] Integration with external monitoring systems
- [ ] Automated incident creation and assignment

### Success Criteria

Your implementation will be evaluated on:

1. **Technical Excellence** (25%)
   - Code quality and architecture
   - Error handling completeness
   - Performance and scalability considerations

2. **Business Value** (25%)
   - Revenue protection mechanisms
   - Customer experience improvements
   - Operational efficiency gains

3. **Innovation** (25%)
   - Creative recovery strategies
   - Advanced analytics capabilities
   - Proactive error prevention

4. **Real-world Applicability** (25%)
   - Enterprise readiness
   - Production deployment considerations
   - Maintainability and extensibility

### Bonus Challenges

For additional complexity, implement:
- **Machine Learning Integration**: Predictive error detection using ML models
- **Multi-Region Support**: Cross-region error correlation and recovery
- **Real-time Streaming**: Event-driven error processing with Apache Kafka
- **Chaos Engineering**: Automated failure injection for resilience testing

---

## 🎯 Professional Tips and Best Practices

### Error Handling Excellence

#### 1. **Strategic Error Classification**
```python
# Professional approach to error taxonomy
class ErrorClassification:
    """
    Strategic framework for error classification in enterprise systems.
    """
    
    @staticmethod
    def classify_by_impact(error_type: str, context: dict) -> str:
        """
        Classify errors by business impact rather than just technical severity.
        """
        # Revenue-impacting errors get highest priority
        if context.get('revenue_at_risk', 0) > 1000:
            return 'revenue_critical'
        
        # Customer-facing errors affect experience
        if context.get('customer_facing', False):
            return 'experience_critical'
        
        # Internal errors affect operations
        return 'operational'
    
    @staticmethod
    def determine_recovery_strategy(error_classification: str) -> str:
        """
        Map error classification to appropriate recovery strategy.
        """
        strategies = {
            'revenue_critical': 'immediate_escalation_with_fallback',
            'experience_critical': 'graceful_degradation',
            'operational': 'automated_retry_with_monitoring'
        }
        return strategies.get(error_classification, 'standard_handling')
```

#### 2. **Context-Aware Error Messages**
```python
# Context-driven user communication
class UserCommunicationEngine:
    """
    Generates contextually appropriate error messages for different user types.
    """
    
    def generate_message(self, error: Exception, user_context: dict) -> str:
        """
        Generate user message based on context and user sophistication.
        """
        user_type = user_context.get('type', 'general')
        error_sensitivity = user_context.get('error_tolerance', 'low')
        
        if user_type == 'developer':
            return self._technical_message(error)
        elif user_type == 'business_user':
            return self._business_message(error)
        else:
            return self._general_user_message(error, error_sensitivity)
    
    def _technical_message(self, error: Exception) -> str:
        """Detailed technical information for developers."""
        return f"Error: {type(error).__name__} - {str(error)}"
    
    def _business_message(self, error: Exception) -> str:
        """Business-focused message highlighting impact."""
        return "A system issue is affecting this business process."
    
    def _general_user_message(self, error: Exception, sensitivity: str) -> str:
        """User-friendly message with appropriate detail level."""
        if sensitivity == 'high':
            return "Something went wrong. Please try again."
        else:
            return "We're experiencing technical difficulties."
```

#### 3. **Proactive Error Prevention**
```python
# Predictive error prevention system
class ErrorPreventionSystem:
    """
    Proactive system for preventing errors before they occur.
    """
    
    def __init__(self):
        self.pattern_detector = ErrorPatternDetector()
        self.threshold_monitor = ThresholdMonitor()
        self.predictive_alerts = PredictiveAlertSystem()
    
    def analyze_system_health(self):
        """
        Continuously analyze system health to prevent errors.
        """
        # Monitor leading indicators
        indicators = {
            'response_time_degradation': self._check_response_times(),
            'error_rate_trending': self._check_error_trends(),
            'resource_utilization': self._check_resource_usage(),
            'dependency_health': self._check_dependencies()
        }
        
        # Predict potential issues
        risk_assessment = self._assess_risk(indicators)
        
        # Take preventive action
        if risk_assessment['level'] == 'high':
            self._initiate_preventive_measures(risk_assessment)
    
    def _assess_risk(self, indicators: dict) -> dict:
        """Assess risk based on multiple indicators."""
        # Sophisticated risk calculation
        risk_score = sum(indicator['risk'] for indicator in indicators.values())
        
        return {
            'level': 'high' if risk_score > 0.7 else 'medium' if risk_score > 0.4 else 'low',
            'primary_concerns': [k for k, v in indicators.items() if v['risk'] > 0.6],
            'recommended_actions': self._generate_recommendations(indicators)
        }
```

#### 4. **Enterprise Error Governance**
```python
# Error governance framework
class ErrorGovernanceFramework:
    """
    Enterprise framework for error handling governance and compliance.
    """
    
    def __init__(self):
        self.compliance_rules = ComplianceRuleEngine()
        self.audit_logger = AuditLogger()
        self.escalation_manager = EscalationManager()
    
    def validate_error_handling(self, service_name: str, error_config: dict) -> dict:
        """
        Validate that error handling meets enterprise standards.
        """
        validation_results = {
            'compliant': True,
            'violations': [],
            'recommendations': []
        }
        
        # Check compliance requirements
        compliance_check = self.compliance_rules.validate(error_config)
        if not compliance_check['passed']:
            validation_results['compliant'] = False
            validation_results['violations'].extend(compliance_check['violations'])
        
        # Check best practices
        best_practices_check = self._validate_best_practices(error_config)
        validation_results['recommendations'].extend(best_practices_check)
        
        return validation_results
    
    def _validate_best_practices(self, config: dict) -> list:
        """Validate adherence to error handling best practices."""
        recommendations = []
        
        if not config.get('structured_logging'):
            recommendations.append("Implement structured logging for better observability")
        
        if not config.get('recovery_strategies'):
            recommendations.append("Define automatic recovery strategies")
        
        if not config.get('user_experience_consideration'):
            recommendations.append("Consider user experience in error message design")
        
        return recommendations
```

### Production Deployment Strategies

#### 1. **Error Handling Maturity Model**
- **Level 1**: Basic try-catch blocks
- **Level 2**: Structured exception hierarchy
- **Level 3**: Comprehensive error recovery
- **Level 4**: Predictive error prevention
- **Level 5**: Self-healing systems

#### 2. **Monitoring and Observability**
- **Real-time Dashboards**: Error rates, trends, and business impact
- **Distributed Tracing**: End-to-end error correlation across services
- **Custom Metrics**: Business-specific error measurements
- **Automated Alerting**: Intelligent alert routing based on context

#### 3. **Continuous Improvement**
- **Error Post-mortems**: Structured analysis of significant errors
- **Pattern Recognition**: Machine learning for error trend detection
- **Chaos Engineering**: Proactive resilience testing
- **Error Budget Management**: SLO-based error allowances

### Industry Standards and Compliance

#### 1. **Security Considerations**
- **Error Information Disclosure**: Prevent sensitive data leaks
- **Audit Trails**: Comprehensive logging for security events
- **Access Controls**: Role-based error information access
- **Encryption**: Secure storage and transmission of error data

#### 2. **Regulatory Compliance**
- **Data Protection**: GDPR, CCPA compliance in error handling
- **Financial Services**: SOX, PCI-DSS error handling requirements
- **Healthcare**: HIPAA considerations for medical data errors
- **International Standards**: ISO 27001, SOC 2 compliance

#### 3. **Performance Optimization**
- **Error Handling Overhead**: Minimize performance impact
- **Caching Strategies**: Cache recovery solutions and error contexts
- **Asynchronous Processing**: Non-blocking error handling
- **Resource Management**: Efficient cleanup in error scenarios

---

## 🏆 Conclusion

Congratulations! You have completed a comprehensive exploration of error handling in Python, covering everything from basic exception handling to enterprise-grade error management systems.

### Key Achievements
- ✅ Mastered fundamental exception handling patterns
- ✅ Designed robust custom exception hierarchies
- ✅ Implemented advanced error recovery mechanisms
- ✅ Built comprehensive logging and debugging systems
- ✅ Created enterprise-grade error management frameworks

### Skills Developed
1. **Technical Mastery**: Advanced Python error handling patterns
2. **System Design**: Enterprise-scale error management architecture
3. **Business Acumen**: Revenue protection and customer experience focus
4. **Operational Excellence**: Production-ready monitoring and alerting
5. **Best Practices**: Industry-standard error handling approaches

### Next Steps
- Apply these patterns to your current projects
- Explore machine learning applications in error prediction
- Study chaos engineering for proactive resilience testing
- Investigate distributed system error handling patterns
- Contribute to open-source error handling libraries

### Professional Development
This lab provides practical skills directly applicable to:
- **Senior Software Engineer** roles focusing on system reliability
- **DevOps/SRE** positions requiring operational excellence
- **Technical Leadership** roles designing error handling strategies
- **Solution Architecture** positions creating enterprise systems
- **Quality Engineering** roles ensuring system robustness

Remember: Great error handling is invisible to users but essential for business success. Continue practicing these patterns and adapting them to your specific use cases!

---

**📝 Lab Completion Checklist:**
- [ ] All exercises completed with working code
- [ ] Verification tests passing
- [ ] Advanced challenge attempted
- [ ] Professional tips reviewed and understood
- [ ] Knowledge applied to a real-world scenario

**🔗 Related Labs:**
- Lab 10: Testing and Quality Assurance
- Lab 11: Performance Optimization
- Lab 12: Concurrency and Async Programming
```
```

```python
# File: custom_exceptions/business_exceptions.py
"""
Custom Exception Hierarchy for Business Applications

This module defines a comprehensive exception hierarchy for business applications,
demonstrating best practices for custom exception design and implementation.

Author: Student Name
Date: 2025-08-06
Version: 1.0
"""

import sys
import traceback
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
from enum import Enum

class ErrorCode(Enum):
    """Standardized error codes for business exceptions."""
    # Authentication and Authorization
    AUTH_INVALID_CREDENTIALS = "AUTH_001"
    AUTH_INSUFFICIENT_PERMISSIONS = "AUTH_002"
    AUTH_TOKEN_EXPIRED = "AUTH_003"
    
    # Business Logic
    BUSINESS_INVALID_OPERATION = "BIZ_001"
    BUSINESS_RULE_VIOLATION = "BIZ_002"
    BUSINESS_STATE_INVALID = "BIZ_003"
    
    # Data and Validation
    DATA_VALIDATION_FAILED = "DATA_001"
    DATA_NOT_FOUND = "DATA_002"
    DATA_CORRUPTION = "DATA_003"
    
    # External Services
    SERVICE_UNAVAILABLE = "SVC_001"
    SERVICE_TIMEOUT = "SVC_002"
    SERVICE_RATE_LIMITED = "SVC_003"
    
    # System and Infrastructure
    SYSTEM_RESOURCE_EXHAUSTED = "SYS_001"
    SYSTEM_CONFIGURATION_ERROR = "SYS_002"

class BaseBusinessException(Exception):
    """
    Base exception class for all business-related exceptions.
    
    Provides common functionality including error codes, context,
    and structured error information.
    """
    
    def __init__(self, message: str, error_code: Optional[ErrorCode] = None,
                 context: Optional[Dict[str, Any]] = None,
                 original_exception: Optional[Exception] = None):
        """
        Initialize the business exception.
        
        Args:
            message: Human-readable error message
            error_code: Standardized error code
            context: Additional context information
            original_exception: Original exception that caused this error
        """
        super().__init__(message)
        self.message = message
        self.error_code = error_code
        self.context = context or {}
        self.original_exception = original_exception
        self.timestamp = datetime.utcnow()
        self.traceback_info = traceback.format_stack()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert exception to dictionary representation."""
        return {
            'exception_type': self.__class__.__name__,
            'message': self.message,
            'error_code': self.error_code.value if self.error_code else None,
            'context': self.context,
            'timestamp': self.timestamp.isoformat(),
            'original_exception': str(self.original_exception) if self.original_exception else None
        }
    
    def __str__(self) -> str:
        """String representation with error code and context."""
        parts = [self.message]
        
        if self.error_code:
            parts.append(f"Error Code: {self.error_code.value}")
        
        if self.context:
            context_str = ", ".join(f"{k}={v}" for k, v in self.context.items())
            parts.append(f"Context: {context_str}")
        
        return " | ".join(parts)

# Authentication and Authorization Exceptions
class AuthenticationException(BaseBusinessException):
    """Base class for authentication-related exceptions."""
    pass

class InvalidCredentialsError(AuthenticationException):
    """Raised when user credentials are invalid."""
    
    def __init__(self, username: str, message: str = "Invalid credentials"):
        super().__init__(
            message=message,
            error_code=ErrorCode.AUTH_INVALID_CREDENTIALS,
            context={'username': username}
        )

class InsufficientPermissionsError(AuthenticationException):
    """Raised when user lacks required permissions."""
    
    def __init__(self, user_id: str, required_permission: str,
                 message: str = "Insufficient permissions"):
        super().__init__(
            message=message,
            error_code=ErrorCode.AUTH_INSUFFICIENT_PERMISSIONS,
            context={
                'user_id': user_id,
                'required_permission': required_permission
            }
        )

class TokenExpiredError(AuthenticationException):
    """Raised when authentication token has expired."""
    
    def __init__(self, token_type: str = "access", 
                 message: str = "Authentication token has expired"):
        super().__init__(
            message=message,
            error_code=ErrorCode.AUTH_TOKEN_EXPIRED,
            context={'token_type': token_type}
        )

# Business Logic Exceptions
class BusinessLogicException(BaseBusinessException):
    """Base class for business logic exceptions."""
    pass

class InvalidOperationError(BusinessLogicException):
    """Raised when an operation is not valid in the current context."""
    
    def __init__(self, operation: str, current_state: str,
                 message: str = "Operation not allowed in current state"):
        super().__init__(
            message=message,
            error_code=ErrorCode.BUSINESS_INVALID_OPERATION,
            context={
                'operation': operation,
                'current_state': current_state
            }
        )

class BusinessRuleViolationError(BusinessLogicException):
    """Raised when a business rule is violated."""
    
    def __init__(self, rule_name: str, rule_description: str,
                 violated_values: Dict[str, Any],
                 message: str = "Business rule violation"):
        super().__init__(
            message=message,
            error_code=ErrorCode.BUSINESS_RULE_VIOLATION,
            context={
                'rule_name': rule_name,
                'rule_description': rule_description,
                'violated_values': violated_values
            }
        )

class InvalidStateError(BusinessLogicException):
    """Raised when an object is in an invalid state for the requested operation."""
    
    def __init__(self, entity_type: str, entity_id: str, current_state: str,
                 expected_states: List[str],
                 message: str = "Entity in invalid state"):
        super().__init__(
            message=message,
            error_code=ErrorCode.BUSINESS_STATE_INVALID,
            context={
                'entity_type': entity_type,
                'entity_id': entity_id,
                'current_state': current_state,
                'expected_states': expected_states
            }
        )

# Data and Validation Exceptions
class DataException(BaseBusinessException):
    """Base class for data-related exceptions."""
    pass

class ValidationError(DataException):
    """Raised when data validation fails."""
    
    def __init__(self, field_name: str, field_value: Any, validation_rule: str,
                 message: str = "Data validation failed"):
        super().__init__(
            message=message,
            error_code=ErrorCode.DATA_VALIDATION_FAILED,
            context={
                'field_name': field_name,
                'field_value': str(field_value),
                'validation_rule': validation_rule
            }
        )

class EntityNotFoundError(DataException):
    """Raised when a requested entity is not found."""
    
    def __init__(self, entity_type: str, entity_id: str,
                 message: str = "Entity not found"):
        super().__init__(
            message=message,
            error_code=ErrorCode.DATA_NOT_FOUND,
            context={
                'entity_type': entity_type,
                'entity_id': entity_id
            }
        )

class DataCorruptionError(DataException):
    """Raised when data corruption is detected."""
    
    def __init__(self, data_source: str, corruption_details: str,
                 message: str = "Data corruption detected"):
        super().__init__(
            message=message,
            error_code=ErrorCode.DATA_CORRUPTION,
            context={
                'data_source': data_source,
                'corruption_details': corruption_details
            }
        )

# External Service Exceptions
class ExternalServiceException(BaseBusinessException):
    """Base class for external service exceptions."""
    pass

class ServiceUnavailableError(ExternalServiceException):
    """Raised when an external service is unavailable."""
    
    def __init__(self, service_name: str, endpoint: str,
                 message: str = "External service unavailable"):
        super().__init__(
            message=message,
            error_code=ErrorCode.SERVICE_UNAVAILABLE,
            context={
                'service_name': service_name,
                'endpoint': endpoint
            }
        )

class ServiceTimeoutError(ExternalServiceException):
    """Raised when an external service call times out."""
    
    def __init__(self, service_name: str, timeout_seconds: float,
                 message: str = "Service call timed out"):
        super().__init__(
            message=message,
            error_code=ErrorCode.SERVICE_TIMEOUT,
            context={
                'service_name': service_name,
                'timeout_seconds': timeout_seconds
            }
        )

class RateLimitExceededError(ExternalServiceException):
    """Raised when service rate limits are exceeded."""
    
    def __init__(self, service_name: str, rate_limit: int, retry_after: Optional[int] = None,
                 message: str = "Rate limit exceeded"):
        super().__init__(
            message=message,
            error_code=ErrorCode.SERVICE_RATE_LIMITED,
            context={
                'service_name': service_name,
                'rate_limit': rate_limit,
                'retry_after': retry_after
            }
        )

# System and Infrastructure Exceptions
class SystemException(BaseBusinessException):
    """Base class for system-level exceptions."""
    pass

class ResourceExhaustedError(SystemException):
    """Raised when system resources are exhausted."""
    
    def __init__(self, resource_type: str, current_usage: float, limit: float,
                 message: str = "System resource exhausted"):
        super().__init__(
            message=message,
            error_code=ErrorCode.SYSTEM_RESOURCE_EXHAUSTED,
            context={
                'resource_type': resource_type,
                'current_usage': current_usage,
                'limit': limit,
                'usage_percentage': (current_usage / limit) * 100
            }
        )

class ConfigurationError(SystemException):
    """Raised when system configuration is invalid."""
    
    def __init__(self, config_key: str, config_value: Any, expected_format: str,
                 message: str = "Invalid system configuration"):
        super().__init__(
            message=message,
            error_code=ErrorCode.SYSTEM_CONFIGURATION_ERROR,
            context={
                'config_key': config_key,
                'config_value': str(config_value),
                'expected_format': expected_format
            }
        )

# Exception Factory and Utilities
class ExceptionFactory:
    """Factory for creating appropriate exception instances."""
    
    @staticmethod
    def create_authentication_error(error_type: str, **kwargs) -> AuthenticationException:
        """Create authentication exception based on error type."""
        error_map = {
            'invalid_credentials': InvalidCredentialsError,
            'insufficient_permissions': InsufficientPermissionsError,
            'token_expired': TokenExpiredError
        }
        
        exception_class = error_map.get(error_type, AuthenticationException)
        return exception_class(**kwargs)
    
    @staticmethod
    def create_business_error(error_type: str, **kwargs) -> BusinessLogicException:
        """Create business logic exception based on error type."""
        error_map = {
            'invalid_operation': InvalidOperationError,
            'rule_violation': BusinessRuleViolationError,
            'invalid_state': InvalidStateError
        }
        
        exception_class = error_map.get(error_type, BusinessLogicException)
        return exception_class(**kwargs)
    
    @staticmethod
    def create_data_error(error_type: str, **kwargs) -> DataException:
        """Create data exception based on error type."""
        error_map = {
            'validation': ValidationError,
            'not_found': EntityNotFoundError,
            'corruption': DataCorruptionError
        }
        
        exception_class = error_map.get(error_type, DataException)
        return exception_class(**kwargs)

def demonstrate_custom_exceptions():
    """Demonstrate custom exception usage and handling."""
    print("=== Custom Exception Demonstration ===\n")
    
    # Test scenarios
    scenarios = [
        {
            'name': 'Authentication Error',
            'exception': InvalidCredentialsError('john_doe', 'Password incorrect'),
            'handler': lambda e: print(f"Auth failed: {e}")
        },
        {
            'name': 'Business Rule Violation',
            'exception': BusinessRuleViolationError(
                'age_requirement',
                'User must be at least 18 years old',
                {'user_age': 16, 'required_age': 18}
            ),
            'handler': lambda e: print(f"Business rule violated: {e}")
        },
        {
            'name': 'Data Validation Error',
            'exception': ValidationError(
                'email',
                'invalid-email',
                'Must be valid email format'
            ),
            'handler': lambda e: print(f"Validation failed: {e}")
        },
        {
            'name': 'Service Unavailable',
            'exception': ServiceUnavailableError(
                'payment_service',
                'https://api.payment.com/v1/charge'
            ),
            'handler': lambda e: print(f"Service error: {e}")
        },
        {
            'name': 'Resource Exhausted',
            'exception': ResourceExhaustedError(
                'memory',
                8.5,  # GB
                8.0   # GB limit
            ),
            'handler': lambda e: print(f"Resource error: {e}")
        }
    ]
    
    for scenario in scenarios:
        print(f"--- {scenario['name']} ---")
        try:
            raise scenario['exception']
        except BaseBusinessException as e:
            scenario['handler'](e)
            print(f"Error dict: {e.to_dict()}")
            print(f"Error code: {e.error_code}")
            print(f"Context: {e.context}")
        print()

if __name__ == "__main__":
    print("Custom Business Exception System\n")
    print("=" * 50)
    
    demonstrate_custom_exceptions()
    
    print("=" * 50)
    print("\nException Hierarchy:")
    
    # Display exception hierarchy
    def print_exception_hierarchy(exc_class, level=0):
        """Recursively print exception hierarchy."""
        indent = "  " * level
        print(f"{indent}{exc_class.__name__}")
        
        for subclass in exc_class.__subclasses__():
            print_exception_hierarchy(subclass, level + 1)
    
    print_exception_hierarchy(BaseBusinessException)
```

---

## 💻 Code Examples

---

## ✅ Verification Tests

Run the following tests to verify your implementation:

### Test 1: Verify Error Handling: try-except-finally blocks, raising custom exceptions Implementation

**Type**: unit_test | **Points**: 10

```python
import unittest

class TestErrorHandlingtry-except-finallyblocks,raisingcustomexceptions(unittest.TestCase):
    
    def test_basic_functionality(self):
        """Test basic functionality of Error Handling: try-except-finally blocks, raising custom exceptions"""
        # Add your test implementation here
        self.assertTrue(True, "Basic functionality test")
    
    def test_edge_cases(self):
        """Test edge cases for Error Handling: try-except-finally blocks, raising custom exceptions"""
        # Add edge case tests here
        self.assertTrue(True, "Edge cases test")
    
    def test_error_handling(self):
        """Test error handling for Error Handling: try-except-finally blocks, raising custom exceptions"""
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

**Question**: Which of the following best describes Error Handling: try-except-finally blocks, raising custom exceptions?

- A fundamental concept in Error Handling: try-except-finally blocks, raising custom exceptions
- An advanced technique in Error Handling: try-except-finally blocks, raising custom exceptions
- A tool used for Error Handling: try-except-finally blocks, raising custom exceptions
- A framework for Error Handling: try-except-finally blocks, raising custom exceptions

**Correct Answer**: A
**Explanation**: Explanation about Error Handling: try-except-finally blocks, raising custom exceptions fundamentals

### Question 2 (15 points)

**Type**: practical

**Question**: Implement a simple example demonstrating Error Handling: try-except-finally blocks, raising custom exceptions

**Requirements**:
- Use appropriate syntax for Error Handling: try-except-finally blocks, raising custom exceptions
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
