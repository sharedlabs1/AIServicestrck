# Generators & Decorators: Advanced Python Features

## 📋 Lab Information

- **Module**: Python Core Programming
- **Lab Number**: 10
- **Difficulty Level**: Advanced
- **Estimated Time**: 4-5 hours
- **Created**: 2025-08-07
- **Updated**: 2025-08-07

---

## 🎯 Learning Objectives

By the end of this lab, you will be able to:

1. **Master Generator Functions**: Create and use generator functions with yield keyword
2. **Implement Generator Expressions**: Build memory-efficient data processing pipelines
3. **Design Custom Decorators**: Create function decorators for cross-cutting concerns
4. **Apply Advanced Decorator Patterns**: Implement decorators with parameters and class decorators
5. **Build Memory-Efficient Solutions**: Use generators for large dataset processing
6. **Create Decorator Libraries**: Design reusable decorator systems for enterprise applications

---

## 📚 Prerequisites

- **Required Knowledge**:
  - Python functions and parameters (Lab 05)
  - Object-oriented programming concepts (Lab 06)
  - Error handling and debugging (Lab 09)
  - Understanding of iterators and iterables
  - Function scope and closures
  - Basic understanding of memory management

- **Required Software**:
  - Python 3.8+ with advanced features
  - VS Code or PyCharm IDE
  - Git for version control
  - Virtual environment tools

---

## 🔧 Environment Setup

### System Requirements
- **Python Version**: 3.8+ (generators and decorators support)
- **Memory**: 16GB RAM recommended (for large dataset exercises)
- **Disk Space**: 10GB free space
- **OS**: Windows 10+, macOS 10.15+, Ubuntu 18.04+
- **Network**: Internet connection for package downloads

### Installation Steps

#### Step 1: Create Advanced Python Environment

```bash
# Create dedicated environment for advanced features
python -m venv advanced_python_env

# Activate environment (Windows)
advanced_python_env\Scripts\activate

# Activate environment (macOS/Linux)
source advanced_python_env/bin/activate

# Upgrade pip and install wheel
python -m pip install --upgrade pip wheel setuptools
```

#### Step 2: Install Required Packages

```bash
# Core packages for advanced Python features
pip install numpy==1.24.3
pip install pandas==2.0.3
pip install matplotlib==3.7.2
pip install seaborn==0.12.2

# Memory profiling and performance tools
pip install memory-profiler==0.61.0
pip install line-profiler==4.1.1
pip install psutil==5.9.5

# Testing and quality tools
pip install pytest==7.4.0
pip install pytest-benchmark==4.0.0
pip install black==23.7.0
pip install flake8==6.0.0

# Advanced development tools
pip install functools32
pip install decorator==5.1.1
pip install wrapt==1.15.0

# Data generation and timing
pip install faker==19.3.0
pip install tqdm==4.65.0

echo "Advanced Python environment setup complete!"
```

#### Step 3: Verify Installation

```python
# verify_installation.py
import sys
import importlib.util

def check_package(package_name):
    spec = importlib.util.find_spec(package_name)
    return spec is not None

packages = [
    'numpy', 'pandas', 'matplotlib', 'memory_profiler',
    'pytest', 'faker', 'tqdm', 'decorator'
]

print("=== Advanced Python Environment Verification ===")
print(f"Python Version: {sys.version}")
print("\nPackage Status:")
for package in packages:
    status = "✅ Installed" if check_package(package) else "❌ Missing"
    print(f"{package:20}: {status}")

print("\n=== Generator and Decorator Support Test ===")

# Test generator syntax
def test_generator():
    yield 1
    yield 2

gen = test_generator()
print(f"Generator created: {type(gen)}")

# Test decorator syntax
def test_decorator(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@test_decorator
def test_function():
    return "decorated"

print(f"Decorator applied: {test_function()}")
print("Environment verification complete! ✅")
```

---

## 🚀 Lab Exercises

### Exercise 1: Generator Functions Fundamentals

**Description**: Master the creation and use of generator functions for memory-efficient data processing

**Time Estimate**: 45-60 minutes

**Learning Goals**:
- Understand yield keyword and generator state
- Create generator functions for different use cases
- Compare memory usage between lists and generators
- Implement generator chains and pipelines

#### 1.1 Basic Generator Functions

```python
# basic_generators.py
import sys
from memory_profiler import profile
import time

class GeneratorBasics:
    """
    Comprehensive examples of basic generator functions
    """
    
    @staticmethod
    def simple_number_generator(n):
        """
        Generate numbers from 0 to n-1
        
        Args:
            n (int): Upper limit (exclusive)
            
        Yields:
            int: Sequential numbers
        """
        print(f"Starting generator for range(0, {n})")
        for i in range(n):
            print(f"Yielding: {i}")
            yield i
        print("Generator exhausted")
    
    @staticmethod
    def fibonacci_generator(limit=None):
        """
        Generate Fibonacci sequence
        
        Args:
            limit (int, optional): Maximum value limit
            
        Yields:
            int: Fibonacci numbers
        """
        a, b = 0, 1
        count = 0
        
        while True:
            if limit and a > limit:
                break
                
            yield a
            a, b = b, a + b
            count += 1
            
            # Prevent infinite memory usage in examples
            if count > 1000:
                break
    
    @staticmethod
    def file_line_generator(filename):
        """
        Read file lines one at a time (memory efficient)
        
        Args:
            filename (str): Path to file
            
        Yields:
            str: File lines
        """
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                line_number = 0
                for line in file:
                    line_number += 1
                    yield line_number, line.strip()
        except FileNotFoundError:
            print(f"File {filename} not found")
            return
    
    @staticmethod
    def data_chunk_generator(data, chunk_size):
        """
        Process data in chunks for memory efficiency
        
        Args:
            data (iterable): Input data
            chunk_size (int): Size of each chunk
            
        Yields:
            list: Data chunks
        """
        chunk = []
        for item in data:
            chunk.append(item)
            if len(chunk) >= chunk_size:
                yield chunk
                chunk = []
        
        # Yield remaining items
        if chunk:
            yield chunk

# Example usage and testing
def test_basic_generators():
    """Test and demonstrate basic generator functionality"""
    
    print("=== Basic Generator Functions Demo ===\n")
    
    # Test 1: Simple number generator
    print("1. Simple Number Generator:")
    gen = GeneratorBasics.simple_number_generator(5)
    print(f"Generator object: {gen}")
    print(f"Generator type: {type(gen)}")
    
    print("\nIterating through generator:")
    for num in gen:
        print(f"Received: {num}")
    
    print("\nTrying to iterate again (generator exhausted):")
    for num in gen:
        print(f"This won't print: {num}")
    
    # Test 2: Fibonacci generator
    print("\n2. Fibonacci Generator:")
    fib_gen = GeneratorBasics.fibonacci_generator(100)
    fib_numbers = list(fib_gen)
    print(f"Fibonacci numbers up to 100: {fib_numbers}")
    
    # Test 3: Memory comparison
    print("\n3. Memory Usage Comparison:")
    
    def create_list(n):
        return [x for x in range(n)]
    
    def create_generator(n):
        return (x for x in range(n))
    
    n = 1000000
    
    # List memory usage
    start_time = time.time()
    big_list = create_list(n)
    list_time = time.time() - start_time
    list_size = sys.getsizeof(big_list)
    
    # Generator memory usage
    start_time = time.time()
    big_gen = create_generator(n)
    gen_time = time.time() - start_time
    gen_size = sys.getsizeof(big_gen)
    
    print(f"List of {n} items:")
    print(f"  Memory: {list_size:,} bytes")
    print(f"  Creation time: {list_time:.6f} seconds")
    
    print(f"Generator for {n} items:")
    print(f"  Memory: {gen_size:,} bytes")
    print(f"  Creation time: {gen_time:.6f} seconds")
    
    print(f"Memory savings: {((list_size - gen_size) / list_size) * 100:.1f}%")
    
    # Test 4: Data chunking
    print("\n4. Data Chunking Generator:")
    large_dataset = list(range(50))
    
    for i, chunk in enumerate(GeneratorBasics.data_chunk_generator(large_dataset, 7)):
        print(f"Chunk {i + 1}: {chunk}")
        if i >= 2:  # Show only first few chunks
            break

if __name__ == "__main__":
    test_basic_generators()
```

#### 1.2 Advanced Generator Patterns

```python
# advanced_generators.py
from typing import Generator, Any, Callable
import random
import time
from datetime import datetime, timedelta

class AdvancedGeneratorPatterns:
    """
    Advanced generator patterns and techniques
    """
    
    @staticmethod
    def stateful_generator():
        """
        Generator that maintains internal state
        
        Yields:
            dict: State information with each yield
        """
        state = {
            'count': 0,
            'sum': 0,
            'average': 0,
            'last_value': None
        }
        
        while True:
            # Receive value from send()
            value = yield state.copy()
            
            if value is not None:
                state['count'] += 1
                state['sum'] += value
                state['average'] = state['sum'] / state['count']
                state['last_value'] = value
    
    @staticmethod
    def generator_pipeline(*generators):
        """
        Create a pipeline of generators
        
        Args:
            *generators: Generator functions to chain
            
        Yields:
            Any: Results from the final generator in pipeline
        """
        def pipeline(data):
            current = data
            for gen_func in generators:
                current = gen_func(current)
            return current
        
        return pipeline
    
    @staticmethod
    def error_handling_generator(data, error_handler=None):
        """
        Generator with built-in error handling
        
        Args:
            data (iterable): Input data
            error_handler (callable): Function to handle errors
            
        Yields:
            Any: Successfully processed items
        """
        for item in data:
            try:
                # Simulate processing that might fail
                if isinstance(item, str) and item.startswith('error'):
                    raise ValueError(f"Processing error for: {item}")
                
                processed = item * 2 if isinstance(item, (int, float)) else str(item).upper()
                yield processed
                
            except Exception as e:
                if error_handler:
                    error_result = error_handler(item, e)
                    if error_result is not None:
                        yield error_result
                else:
                    print(f"Error processing {item}: {e}")
                    continue
    
    @staticmethod
    def timed_generator(interval_seconds=1):
        """
        Generator that yields values at timed intervals
        
        Args:
            interval_seconds (float): Interval between yields
            
        Yields:
            datetime: Current timestamp
        """
        while True:
            yield datetime.now()
            time.sleep(interval_seconds)
    
    @staticmethod
    def conditional_generator(data, condition_func):
        """
        Generator that filters based on condition
        
        Args:
            data (iterable): Input data
            condition_func (callable): Function returning boolean
            
        Yields:
            Any: Items meeting condition
        """
        for item in data:
            if condition_func(item):
                yield item
    
    @staticmethod
    def batched_generator(data, batch_size, include_partial=True):
        """
        Group data into batches
        
        Args:
            data (iterable): Input data
            batch_size (int): Size of each batch
            include_partial (bool): Include partial final batch
            
        Yields:
            list: Batches of data
        """
        batch = []
        for item in data:
            batch.append(item)
            if len(batch) >= batch_size:
                yield batch
                batch = []
        
        if batch and include_partial:
            yield batch

# Example usage and testing
def test_advanced_generators():
    """Test advanced generator patterns"""
    
    print("=== Advanced Generator Patterns Demo ===\n")
    
    # Test 1: Stateful generator
    print("1. Stateful Generator:")
    state_gen = AdvancedGeneratorPatterns.stateful_generator()
    
    # Initialize generator
    initial_state = next(state_gen)
    print(f"Initial state: {initial_state}")
    
    # Send values to generator
    values = [10, 20, 30, 40, 50]
    for value in values:
        state = state_gen.send(value)
        print(f"After sending {value}: {state}")
    
    # Test 2: Error handling generator
    print("\n2. Error Handling Generator:")
    test_data = [1, 2, 'error_item', 4, 5, 'error_again', 7]
    
    def error_handler(item, error):
        print(f"  Handled error for {item}: {error}")
        return f"RECOVERED_FROM_{item}"
    
    print("Processing with error handling:")
    error_gen = AdvancedGeneratorPatterns.error_handling_generator(
        test_data, error_handler
    )
    
    for result in error_gen:
        print(f"  Result: {result}")
    
    # Test 3: Conditional generator
    print("\n3. Conditional Generator:")
    numbers = range(1, 21)
    
    # Filter even numbers
    even_gen = AdvancedGeneratorPatterns.conditional_generator(
        numbers, lambda x: x % 2 == 0
    )
    even_numbers = list(even_gen)
    print(f"Even numbers: {even_numbers}")
    
    # Filter numbers divisible by 3
    div_by_3_gen = AdvancedGeneratorPatterns.conditional_generator(
        numbers, lambda x: x % 3 == 0
    )
    div_by_3 = list(div_by_3_gen)
    print(f"Numbers divisible by 3: {div_by_3}")
    
    # Test 4: Batched generator
    print("\n4. Batched Generator:")
    large_dataset = list(range(1, 26))
    
    batch_gen = AdvancedGeneratorPatterns.batched_generator(
        large_dataset, batch_size=7
    )
    
    for i, batch in enumerate(batch_gen):
        print(f"Batch {i + 1}: {batch}")

if __name__ == "__main__":
    test_advanced_generators()
```

### Exercise 2: Decorator Fundamentals and Design Patterns

**Description**: Learn to create and apply decorators for cross-cutting concerns like logging, timing, and validation

**Time Estimate**: 60-75 minutes

**Learning Goals**:
- Understand decorator syntax and function wrapping
- Create decorators with and without parameters
- Implement decorators for common use cases
- Design decorator libraries for enterprise applications

#### 2.1 Basic Decorator Patterns

```python
# basic_decorators.py
import functools
import time
from datetime import datetime
from typing import Any, Callable, Dict, List

class BasicDecorators:
    """
    Collection of fundamental decorator patterns
    """
    
    @staticmethod
    def timing_decorator(func: Callable) -> Callable:
        """
        Measure and log function execution time
        
        Args:
            func: Function to decorate
            
        Returns:
            Decorated function
        """
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            start_time = time.time()
            result = func(*args, **kwargs)
            end_time = time.time()
            
            execution_time = end_time - start_time
            print(f"Function '{func.__name__}' executed in {execution_time:.4f} seconds")
            
            return result
        return wrapper
    
    @staticmethod
    def logging_decorator(log_args=True, log_result=True):
        """
        Parameterized decorator for logging function calls
        
        Args:
            log_args: Whether to log function arguments
            log_result: Whether to log function result
            
        Returns:
            Decorator function
        """
        def decorator(func: Callable) -> Callable:
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                # Log function entry
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                print(f"[{timestamp}] Calling function: {func.__name__}")
                
                if log_args and (args or kwargs):
                    print(f"  Arguments: args={args}, kwargs={kwargs}")
                
                # Execute function
                result = func(*args, **kwargs)
                
                # Log function exit
                if log_result:
                    print(f"  Result: {result}")
                
                print(f"[{timestamp}] Function {func.__name__} completed")
                return result
            
            return wrapper
        return decorator
    
    @staticmethod
    def retry_decorator(max_attempts=3, delay=1, exceptions=(Exception,)):
        """
        Retry decorator for handling transient failures
        
        Args:
            max_attempts: Maximum number of retry attempts
            delay: Delay between retries in seconds
            exceptions: Tuple of exceptions to catch and retry
            
        Returns:
            Decorator function
        """
        def decorator(func: Callable) -> Callable:
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                last_exception = None
                
                for attempt in range(1, max_attempts + 1):
                    try:
                        return func(*args, **kwargs)
                    except exceptions as e:
                        last_exception = e
                        if attempt < max_attempts:
                            print(f"Attempt {attempt} failed: {e}. Retrying in {delay} seconds...")
                            time.sleep(delay)
                        else:
                            print(f"All {max_attempts} attempts failed")
                
                # If all retries failed, raise the last exception
                raise last_exception
            
            return wrapper
        return decorator
    
    @staticmethod
    def validate_types(**type_checks):
        """
        Type validation decorator
        
        Args:
            **type_checks: Keyword arguments mapping parameter names to expected types
            
        Returns:
            Decorator function
        """
        def decorator(func: Callable) -> Callable:
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                # Get function signature
                import inspect
                sig = inspect.signature(func)
                bound_args = sig.bind(*args, **kwargs)
                bound_args.apply_defaults()
                
                # Validate types
                for param_name, expected_type in type_checks.items():
                    if param_name in bound_args.arguments:
                        value = bound_args.arguments[param_name]
                        if not isinstance(value, expected_type):
                            raise TypeError(
                                f"Parameter '{param_name}' must be of type {expected_type.__name__}, "
                                f"got {type(value).__name__}"
                            )
                
                return func(*args, **kwargs)
            
            return wrapper
        return decorator
    
    @staticmethod
    def cache_decorator(max_size=128):
        """
        Simple caching decorator
        
        Args:
            max_size: Maximum number of cached results
            
        Returns:
            Decorator function
        """
        def decorator(func: Callable) -> Callable:
            cache = {}
            
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                # Create cache key from arguments
                key = str(args) + str(sorted(kwargs.items()))
                
                if key in cache:
                    print(f"Cache hit for {func.__name__}")
                    return cache[key]
                
                # Execute function and cache result
                result = func(*args, **kwargs)
                
                # Implement simple LRU by removing oldest entries
                if len(cache) >= max_size:
                    oldest_key = next(iter(cache))
                    del cache[oldest_key]
                
                cache[key] = result
                print(f"Cache miss for {func.__name__}, result cached")
                return result
            
            # Add cache inspection methods
            wrapper.cache = cache
            wrapper.cache_info = lambda: {
                'size': len(cache),
                'max_size': max_size,
                'keys': list(cache.keys())
            }
            
            return wrapper
        return decorator

# Example usage and testing
def test_basic_decorators():
    """Test basic decorator functionality"""
    
    print("=== Basic Decorators Demo ===\n")
    
    # Test 1: Timing decorator
    print("1. Timing Decorator:")
    
    @BasicDecorators.timing_decorator
    def slow_function(n):
        """Simulate slow function"""
        time.sleep(0.1)
        return sum(range(n))
    
    result = slow_function(1000)
    print(f"Result: {result}\n")
    
    # Test 2: Logging decorator
    print("2. Logging Decorator:")
    
    @BasicDecorators.logging_decorator(log_args=True, log_result=True)
    def calculate_area(length, width, unit="m²"):
        """Calculate rectangle area"""
        return length * width
    
    area = calculate_area(5, 3, unit="cm²")
    print()
    
    # Test 3: Retry decorator
    print("3. Retry Decorator:")
    
    @BasicDecorators.retry_decorator(max_attempts=3, delay=0.5)
    def unreliable_function():
        """Simulate unreliable function"""
        import random
        if random.random() < 0.7:  # 70% failure rate
            raise ConnectionError("Network connection failed")
        return "Success!"
    
    try:
        result = unreliable_function()
        print(f"Final result: {result}\n")
    except Exception as e:
        print(f"Function failed permanently: {e}\n")
    
    # Test 4: Type validation decorator
    print("4. Type Validation Decorator:")
    
    @BasicDecorators.validate_types(name=str, age=int, score=float)
    def create_student_record(name, age, score):
        """Create student record with type validation"""
        return {
            'name': name,
            'age': age,
            'score': score,
            'grade': 'A' if score >= 90 else 'B' if score >= 80 else 'C'
        }
    
    # Valid call
    try:
        student = create_student_record("Alice", 20, 95.5)
        print(f"Valid student record: {student}")
    except TypeError as e:
        print(f"Type error: {e}")
    
    # Invalid call
    try:
        invalid_student = create_student_record("Bob", "twenty", 85.0)
        print(f"This shouldn't print: {invalid_student}")
    except TypeError as e:
        print(f"Caught type error: {e}")
    
    # Test 5: Cache decorator
    print("\n5. Cache Decorator:")
    
    @BasicDecorators.cache_decorator(max_size=3)
    def expensive_calculation(x, y):
        """Simulate expensive calculation"""
        time.sleep(0.1)  # Simulate processing time
        return x ** y
    
    # Test caching behavior
    print("First calls (cache misses):")
    print(f"2^3 = {expensive_calculation(2, 3)}")
    print(f"3^4 = {expensive_calculation(3, 4)}")
    print(f"5^2 = {expensive_calculation(5, 2)}")
    
    print("\nSecond calls (cache hits):")
    print(f"2^3 = {expensive_calculation(2, 3)}")
    print(f"3^4 = {expensive_calculation(3, 4)}")
    
    print(f"\nCache info: {expensive_calculation.cache_info()}")

if __name__ == "__main__":
    test_basic_decorators()
```

#### 2.2 Advanced Decorator Techniques

```python
# advanced_decorators.py
import functools
import inspect
import threading
import time
from collections import defaultdict
from contextlib import contextmanager
from typing import Any, Callable, Dict, List, Optional

class AdvancedDecorators:
    """
    Advanced decorator patterns and techniques
    """
    
    @staticmethod
    def rate_limit(calls_per_second=1):
        """
        Rate limiting decorator
        
        Args:
            calls_per_second: Maximum allowed calls per second
            
        Returns:
            Decorator function
        """
        def decorator(func: Callable) -> Callable:
            last_called = [0.0]
            lock = threading.Lock()
            
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                with lock:
                    elapsed = time.time() - last_called[0]
                    min_interval = 1.0 / calls_per_second
                    
                    if elapsed < min_interval:
                        sleep_time = min_interval - elapsed
                        time.sleep(sleep_time)
                    
                    last_called[0] = time.time()
                    return func(*args, **kwargs)
            
            return wrapper
        return decorator
    
    @staticmethod
    def monitor_performance(threshold_seconds=1.0):
        """
        Performance monitoring decorator
        
        Args:
            threshold_seconds: Performance threshold for warnings
            
        Returns:
            Decorator function
        """
        def decorator(func: Callable) -> Callable:
            performance_data = {
                'total_calls': 0,
                'total_time': 0.0,
                'slowest_call': 0.0,
                'fastest_call': float('inf'),
                'average_time': 0.0
            }
            
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                start_time = time.time()
                result = func(*args, **kwargs)
                end_time = time.time()
                
                execution_time = end_time - start_time
                
                # Update performance statistics
                performance_data['total_calls'] += 1
                performance_data['total_time'] += execution_time
                performance_data['slowest_call'] = max(
                    performance_data['slowest_call'], execution_time
                )
                performance_data['fastest_call'] = min(
                    performance_data['fastest_call'], execution_time
                )
                performance_data['average_time'] = (
                    performance_data['total_time'] / performance_data['total_calls']
                )
                
                # Warning for slow calls
                if execution_time > threshold_seconds:
                    print(f"⚠️  Slow call detected: {func.__name__} took {execution_time:.4f}s")
                
                return result
            
            # Add performance reporting method
            def get_performance_report():
                if performance_data['fastest_call'] == float('inf'):
                    performance_data['fastest_call'] = 0.0
                
                return f"""
Performance Report for {func.__name__}:
  Total calls: {performance_data['total_calls']}
  Total time: {performance_data['total_time']:.4f}s
  Average time: {performance_data['average_time']:.4f}s
  Fastest call: {performance_data['fastest_call']:.4f}s
  Slowest call: {performance_data['slowest_call']:.4f}s
                """.strip()
            
            wrapper.get_performance_report = get_performance_report
            wrapper.performance_data = performance_data
            
            return wrapper
        return decorator
    
    @staticmethod
    def access_control(required_permissions: List[str]):
        """
        Access control decorator
        
        Args:
            required_permissions: List of required permissions
            
        Returns:
            Decorator function
        """
        def decorator(func: Callable) -> Callable:
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                # Extract user context (in real app, this would come from session/token)
                user_permissions = kwargs.pop('user_permissions', [])
                
                # Check permissions
                missing_permissions = set(required_permissions) - set(user_permissions)
                
                if missing_permissions:
                    raise PermissionError(
                        f"Access denied. Missing permissions: {list(missing_permissions)}"
                    )
                
                print(f"✅ Access granted to {func.__name__}")
                return func(*args, **kwargs)
            
            return wrapper
        return decorator
    
    @staticmethod
    def circuit_breaker(failure_threshold=5, recovery_timeout=60):
        """
        Circuit breaker pattern decorator
        
        Args:
            failure_threshold: Number of failures before opening circuit
            recovery_timeout: Seconds to wait before attempting recovery
            
        Returns:
            Decorator function
        """
        def decorator(func: Callable) -> Callable:
            state = {
                'failures': 0,
                'last_failure_time': None,
                'state': 'CLOSED'  # CLOSED, OPEN, HALF_OPEN
            }
            
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                current_time = time.time()
                
                # Check if circuit should be half-open
                if (state['state'] == 'OPEN' and 
                    state['last_failure_time'] and
                    current_time - state['last_failure_time'] > recovery_timeout):
                    state['state'] = 'HALF_OPEN'
                    print(f"Circuit breaker for {func.__name__}: HALF_OPEN (testing)")
                
                # Reject calls if circuit is open
                if state['state'] == 'OPEN':
                    raise Exception(
                        f"Circuit breaker OPEN for {func.__name__}. "
                        f"Try again after {recovery_timeout} seconds."
                    )
                
                try:
                    result = func(*args, **kwargs)
                    
                    # Success: reset failure count and close circuit
                    if state['state'] == 'HALF_OPEN':
                        print(f"Circuit breaker for {func.__name__}: CLOSED (recovered)")
                        state['state'] = 'CLOSED'
                        state['failures'] = 0
                    
                    return result
                    
                except Exception as e:
                    state['failures'] += 1
                    state['last_failure_time'] = current_time
                    
                    # Open circuit if threshold reached
                    if state['failures'] >= failure_threshold:
                        state['state'] = 'OPEN'
                        print(
                            f"Circuit breaker for {func.__name__}: OPEN "
                            f"(failures: {state['failures']})"
                        )
                    
                    raise e
            
            # Add status method
            wrapper.get_circuit_status = lambda: state.copy()
            
            return wrapper
        return decorator
    
    @staticmethod
    def deprecated(reason="", version="", alternative=""):
        """
        Mark functions as deprecated
        
        Args:
            reason: Reason for deprecation
            version: Version when deprecated
            alternative: Suggested alternative
            
        Returns:
            Decorator function
        """
        def decorator(func: Callable) -> Callable:
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                import warnings
                
                message = f"Function {func.__name__} is deprecated"
                if version:
                    message += f" since version {version}"
                if reason:
                    message += f". Reason: {reason}"
                if alternative:
                    message += f". Use {alternative} instead"
                
                warnings.warn(message, DeprecationWarning, stacklevel=2)
                
                return func(*args, **kwargs)
            
            return wrapper
        return decorator

# Testing advanced decorators
def test_advanced_decorators():
    """Test advanced decorator functionality"""
    
    print("=== Advanced Decorators Demo ===\n")
    
    # Test 1: Rate limiting
    print("1. Rate Limiting Decorator:")
    
    @AdvancedDecorators.rate_limit(calls_per_second=2)
    def api_call(endpoint):
        """Simulate API call"""
        return f"Called {endpoint} at {time.time():.2f}"
    
    print("Making rapid API calls (rate limited to 2/second):")
    for i in range(3):
        result = api_call(f"/api/data/{i}")
        print(f"  {result}")
    
    # Test 2: Performance monitoring
    print("\n2. Performance Monitoring Decorator:")
    
    @AdvancedDecorators.monitor_performance(threshold_seconds=0.05)
    def data_processing(size, delay=0):
        """Simulate data processing"""
        time.sleep(delay)
        return [i ** 2 for i in range(size)]
    
    # Make several calls with different performance characteristics
    data_processing(100, delay=0.01)  # Fast call
    data_processing(1000, delay=0.02)  # Normal call
    data_processing(10000, delay=0.1)  # Slow call (triggers warning)
    
    print(data_processing.get_performance_report())
    
    # Test 3: Access control
    print("\n3. Access Control Decorator:")
    
    @AdvancedDecorators.access_control(['read_data', 'write_data'])
    def sensitive_operation(data):
        """Perform sensitive operation"""
        return f"Processed sensitive data: {data}"
    
    # Test with sufficient permissions
    try:
        result = sensitive_operation(
            "confidential", 
            user_permissions=['read_data', 'write_data', 'admin']
        )
        print(f"  Success: {result}")
    except PermissionError as e:
        print(f"  Permission denied: {e}")
    
    # Test with insufficient permissions
    try:
        result = sensitive_operation(
            "confidential", 
            user_permissions=['read_data']
        )
        print(f"  This shouldn't print: {result}")
    except PermissionError as e:
        print(f"  Expected permission denied: {e}")
    
    # Test 4: Circuit breaker
    print("\n4. Circuit Breaker Decorator:")
    
    @AdvancedDecorators.circuit_breaker(failure_threshold=3, recovery_timeout=2)
    def unreliable_service(fail_probability=0.8):
        """Simulate unreliable external service"""
        import random
        if random.random() < fail_probability:
            raise ConnectionError("Service unavailable")
        return "Service response: OK"
    
    # Trigger circuit breaker
    print("Testing circuit breaker (high failure rate):")
    for i in range(6):
        try:
            result = unreliable_service(fail_probability=0.9)
            print(f"  Call {i+1}: {result}")
        except Exception as e:
            print(f"  Call {i+1}: Failed - {e}")
    
    print(f"Circuit status: {unreliable_service.get_circuit_status()}")

if __name__ == "__main__":
    test_advanced_decorators()
```

### Exercise 3: Generator Expressions and Comprehensions

**Description**: Master generator expressions for memory-efficient data processing and learn to build complex data pipelines

**Time Estimate**: 45-60 minutes

**Learning Goals**:
- Create generator expressions for various use cases
- Build data processing pipelines with generators
- Compare performance between list comprehensions and generator expressions
- Implement complex data transformations with generators

```python
# generator_expressions.py
import sys
import time
import itertools
import random
from memory_profiler import profile
from typing import Generator, Iterable, Any

class GeneratorExpressions:
    """
    Comprehensive examples of generator expressions and data pipelines
    """
    
    @staticmethod
    def basic_generator_expressions():
        """
        Demonstrate basic generator expression syntax and usage
        """
        print("=== Basic Generator Expressions ===\n")
        
        # Simple generator expression
        squares_gen = (x**2 for x in range(10))
        print(f"Generator object: {squares_gen}")
        print(f"Squares: {list(squares_gen)}")
        
        # Generator expression with condition
        even_squares_gen = (x**2 for x in range(20) if x % 2 == 0)
        print(f"Even squares: {list(even_squares_gen)}")
        
        # Nested generator expressions
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        flattened_gen = (item for row in matrix for item in row)
        print(f"Flattened matrix: {list(flattened_gen)}")
        
        # Generator expression with function call
        def process_item(x):
            return x * 2 + 1
        
        processed_gen = (process_item(x) for x in range(5))
        print(f"Processed items: {list(processed_gen)}")
    
    @staticmethod
    def memory_efficiency_comparison():
        """
        Compare memory usage between list comprehensions and generator expressions
        """
        print("\n=== Memory Efficiency Comparison ===\n")
        
        n = 1000000
        
        # List comprehension - creates entire list in memory
        print("Creating list comprehension...")
        start_time = time.time()
        list_comp = [x**2 for x in range(n)]
        list_time = time.time() - start_time
        list_memory = sys.getsizeof(list_comp)
        
        # Generator expression - creates iterator object
        print("Creating generator expression...")
        start_time = time.time()
        gen_expr = (x**2 for x in range(n))
        gen_time = time.time() - start_time
        gen_memory = sys.getsizeof(gen_expr)
        
        print(f"List comprehension:")
        print(f"  Memory: {list_memory:,} bytes")
        print(f"  Creation time: {list_time:.6f} seconds")
        
        print(f"Generator expression:")
        print(f"  Memory: {gen_memory:,} bytes")
        print(f"  Creation time: {gen_time:.6f} seconds")
        
        memory_savings = ((list_memory - gen_memory) / list_memory) * 100
        print(f"Memory savings: {memory_savings:.1f}%")
        
        # Test iteration performance
        print("\nIteration performance:")
        
        # Time list iteration
        start_time = time.time()
        total = sum(list_comp[:10000])  # Sample first 10k elements
        list_iter_time = time.time() - start_time
        
        # Time generator iteration
        gen_expr = (x**2 for x in range(n))  # Recreate generator
        start_time = time.time()
        total = sum(itertools.islice(gen_expr, 10000))  # Sample first 10k elements
        gen_iter_time = time.time() - start_time
        
        print(f"List iteration (10k elements): {list_iter_time:.6f} seconds")
        print(f"Generator iteration (10k elements): {gen_iter_time:.6f} seconds")
    
    @staticmethod
    def data_processing_pipelines():
        """
        Build complex data processing pipelines using generators
        """
        print("\n=== Data Processing Pipelines ===\n")
        
        # Sample dataset
        raw_data = [
            {'name': 'Alice', 'age': 30, 'salary': 75000, 'department': 'Engineering'},
            {'name': 'Bob', 'age': 25, 'salary': 65000, 'department': 'Marketing'},
            {'name': 'Charlie', 'age': 35, 'salary': 95000, 'department': 'Engineering'},
            {'name': 'Diana', 'age': 28, 'salary': 70000, 'department': 'Sales'},
            {'name': 'Eve', 'age': 32, 'salary': 80000, 'department': 'Engineering'},
            {'name': 'Frank', 'age': 29, 'salary': 72000, 'department': 'Marketing'},
        ]
        
        # Pipeline 1: Filter and transform engineering employees
        engineering_pipeline = (
            employee['salary'] * 1.1  # 10% bonus
            for employee in raw_data 
            if employee['department'] == 'Engineering' and employee['age'] > 30
        )
        
        print("Engineering employees (age > 30) with 10% bonus:")
        for salary in engineering_pipeline:
            print(f"  Salary with bonus: ${salary:,.2f}")
        
        # Pipeline 2: Complex data transformation
        def salary_grade(salary):
            if salary >= 90000:
                return 'Senior'
            elif salary >= 70000:
                return 'Mid'
            else:
                return 'Junior'
        
        employee_grades = (
            {
                'name': emp['name'],
                'grade': salary_grade(emp['salary']),
                'bonus_eligible': emp['age'] >= 30
            }
            for emp in raw_data
        )
        
        print("\nEmployee grades and bonus eligibility:")
        for emp_info in employee_grades:
            print(f"  {emp_info}")
        
        # Pipeline 3: Aggregation using generators
        department_stats = {}
        
        # Group by department using generator
        for dept in set(emp['department'] for emp in raw_data):
            dept_employees = (emp for emp in raw_data if emp['department'] == dept)
            salaries = [emp['salary'] for emp in dept_employees]
            
            department_stats[dept] = {
                'count': len(salaries),
                'avg_salary': sum(salaries) / len(salaries),
                'total_payroll': sum(salaries)
            }
        
        print("\nDepartment statistics:")
        for dept, stats in department_stats.items():
            print(f"  {dept}: {stats}")
    
    @staticmethod
    def advanced_generator_patterns():
        """
        Demonstrate advanced generator expression patterns
        """
        print("\n=== Advanced Generator Patterns ===\n")
        
        # Pattern 1: Conditional generator expressions
        def conditional_processor(data, condition_func, transform_func):
            """Apply transformation only when condition is met"""
            return (
                transform_func(item) if condition_func(item) else item
                for item in data
            )
        
        numbers = range(1, 11)
        processed = conditional_processor(
            numbers,
            lambda x: x % 2 == 0,  # Even numbers only
            lambda x: x ** 2       # Square them
        )
        
        print("Conditional processing (square even numbers only):")
        print(f"  Result: {list(processed)}")
        
        # Pattern 2: Generator expressions with multiple sources
        list1 = [1, 2, 3]
        list2 = [10, 20, 30]
        list3 = [100, 200, 300]
        
        # Combine multiple sources
        combined = (a + b + c for a, b, c in zip(list1, list2, list3))
        print(f"\nCombined from multiple sources: {list(combined)}")
        
        # Pattern 3: Nested generator expressions for matrix operations
        matrix1 = [[1, 2], [3, 4]]
        matrix2 = [[5, 6], [7, 8]]
        
        # Element-wise addition
        matrix_sum = [
            [a + b for a, b in zip(row1, row2)]
            for row1, row2 in zip(matrix1, matrix2)
        ]
        print(f"\nMatrix addition: {matrix_sum}")
        
        # Flatten using generator expression
        flattened_sum = (element for row in matrix_sum for element in row)
        print(f"Flattened result: {list(flattened_sum)}")
        
        # Pattern 4: Generator expressions with external functions
        def fibonacci_gen(n):
            """Generate first n Fibonacci numbers"""
            a, b = 0, 1
            for _ in range(n):
                yield a
                a, b = b, a + b
        
        # Use generator in expression
        fib_squares = (x**2 for x in fibonacci_gen(10))
        print(f"\nFibonacci squares: {list(fib_squares)}")
        
        # Pattern 5: Lazy evaluation chain
        def lazy_chain(*iterables):
            """Chain multiple iterables lazily"""
            return (item for iterable in iterables for item in iterable)
        
        chained = lazy_chain(range(3), ['a', 'b'], [10, 20])
        print(f"Lazy chained result: {list(chained)}")

# File processing with generators
class FileProcessingGenerators:
    """
    Generators for efficient file processing
    """
    
    @staticmethod
    def create_sample_data():
        """Create sample data files for testing"""
        import csv
        
        # Create sample CSV file
        with open('sample_data.csv', 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['id', 'name', 'age', 'salary', 'department'])
            
            for i in range(1000):
                writer.writerow([
                    i,
                    f'Employee_{i}',
                    random.randint(22, 65),
                    random.randint(40000, 120000),
                    random.choice(['Engineering', 'Marketing', 'Sales', 'HR'])
                ])
        
        # Create sample log file
        with open('sample_log.txt', 'w', encoding='utf-8') as logfile:
            for i in range(1000):
                level = random.choice(['INFO', 'WARNING', 'ERROR', 'DEBUG'])
                message = f"Log entry {i}: Something happened in the system"
                logfile.write(f"2024-01-{(i%30)+1:02d} 10:{(i%60):02d}:00 [{level}] {message}\n")
    
    @staticmethod
    def csv_generator(filename):
        """Generate rows from CSV file"""
        import csv
        with open(filename, 'r', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                yield row
    
    @staticmethod
    def log_parser_generator(filename, level_filter=None):
        """Parse log file and filter by level"""
        with open(filename, 'r', encoding='utf-8') as logfile:
            for line_number, line in enumerate(logfile, 1):
                try:
                    parts = line.strip().split(' ', 3)
                    if len(parts) >= 4:
                        date, time_part, level, message = parts
                        level = level.strip('[]')
                        
                        if level_filter is None or level == level_filter:
                            yield {
                                'line_number': line_number,
                                'date': date,
                                'time': time_part,
                                'level': level,
                                'message': message
                            }
                except Exception as e:
                    print(f"Error parsing line {line_number}: {e}")
    
    @staticmethod
    def test_file_generators():
        """Test file processing generators"""
        print("\n=== File Processing Generators ===\n")
        
        # Create sample data
        FileProcessingGenerators.create_sample_data()
        
        # Process CSV with generator expressions
        print("1. CSV Processing with Generators:")
        
        # High salary employees in Engineering
        high_salary_eng = (
            row for row in FileProcessingGenerators.csv_generator('sample_data.csv')
            if int(row['salary']) > 80000 and row['department'] == 'Engineering'
        )
        
        count = 0
        for employee in high_salary_eng:
            if count < 5:  # Show first 5
                print(f"  {employee['name']}: ${employee['salary']} ({employee['department']})")
                count += 1
            else:
                break
        
        # Process log file
        print("\n2. Log File Processing:")
        
        # Filter ERROR level logs
        error_logs = FileProcessingGenerators.log_parser_generator('sample_log.txt', 'ERROR')
        
        error_count = 0
        for log_entry in error_logs:
            if error_count < 3:  # Show first 3 errors
                print(f"  Line {log_entry['line_number']}: {log_entry['date']} {log_entry['time']} - {log_entry['message']}")
                error_count += 1
            else:
                break
        
        # Count total errors efficiently
        total_errors = sum(1 for _ in FileProcessingGenerators.log_parser_generator('sample_log.txt', 'ERROR'))
        print(f"\n  Total ERROR logs: {total_errors}")

# Main test function
def test_generator_expressions():
    """Test all generator expression functionality"""
    
    gen_expr = GeneratorExpressions()
    
    gen_expr.basic_generator_expressions()
    gen_expr.memory_efficiency_comparison()
    gen_expr.data_processing_pipelines()
    gen_expr.advanced_generator_patterns()
    
    file_gen = FileProcessingGenerators()
    file_gen.test_file_generators()

if __name__ == "__main__":
    test_generator_expressions()
```

### Exercise 4: Class Decorators and Meta-Programming

**Description**: Learn advanced decorator patterns including class decorators, property decorators, and meta-programming techniques

**Time Estimate**: 60-75 minutes

**Learning Goals**:
- Create and apply class decorators
- Use property decorators for elegant attribute access
- Implement meta-programming patterns with decorators
- Build decorator-based frameworks

```python
# class_decorators.py
import functools
import time
from datetime import datetime
from typing import Any, Dict, List, Type

class ClassDecorators:
    """
    Advanced class decorator patterns and meta-programming
    """
    
    @staticmethod
    def singleton(cls):
        """
        Singleton pattern using class decorator
        
        Args:
            cls: Class to make singleton
            
        Returns:
            Modified class with singleton behavior
        """
        instances = {}
        
        @functools.wraps(cls)
        def get_instance(*args, **kwargs):
            if cls not in instances:
                instances[cls] = cls(*args, **kwargs)
            return instances[cls]
        
        return get_instance
    
    @staticmethod
    def auto_repr(cls):
        """
        Automatically generate __repr__ method for class
        
        Args:
            cls: Class to add __repr__ to
            
        Returns:
            Modified class with __repr__ method
        """
        def __repr__(self):
            class_name = self.__class__.__name__
            attrs = []
            
            for attr_name in dir(self):
                if not attr_name.startswith('_') and not callable(getattr(self, attr_name)):
                    attr_value = getattr(self, attr_name)
                    attrs.append(f"{attr_name}={repr(attr_value)}")
            
            return f"{class_name}({', '.join(attrs)})"
        
        cls.__repr__ = __repr__
        return cls
    
    @staticmethod
    def add_methods(**methods):
        """
        Dynamically add methods to a class
        
        Args:
            **methods: Methods to add as keyword arguments
            
        Returns:
            Class decorator function
        """
        def decorator(cls):
            for method_name, method_func in methods.items():
                setattr(cls, method_name, method_func)
            return cls
        
        return decorator
    
    @staticmethod
    def track_instances(cls):
        """
        Track all instances of a class
        
        Args:
            cls: Class to track instances for
            
        Returns:
            Modified class with instance tracking
        """
        original_init = cls.__init__
        cls._instances = []
        
        def new_init(self, *args, **kwargs):
            original_init(self, *args, **kwargs)
            cls._instances.append(self)
        
        cls.__init__ = new_init
        
        @classmethod
        def get_instances(cls):
            return cls._instances.copy()
        
        @classmethod
        def instance_count(cls):
            return len(cls._instances)
        
        cls.get_instances = get_instances
        cls.instance_count = instance_count
        
        return cls
    
    @staticmethod
    def validate_attributes(**validators):
        """
        Add attribute validation to a class
        
        Args:
            **validators: Validation functions for attributes
            
        Returns:
            Class decorator function
        """
        def decorator(cls):
            original_setattr = cls.__setattr__
            
            def validated_setattr(self, name, value):
                if name in validators:
                    validator = validators[name]
                    if not validator(value):
                        raise ValueError(f"Invalid value for {name}: {value}")
                
                original_setattr(self, name, value)
            
            cls.__setattr__ = validated_setattr
            return cls
        
        return decorator

class PropertyDecorators:
    """
    Advanced property decorator patterns
    """
    
    @staticmethod
    def cached_property(func):
        """
        Property that caches its result after first access
        
        Args:
            func: Function to make into cached property
            
        Returns:
            Cached property descriptor
        """
        attr_name = f"_{func.__name__}_cached_value"
        
        @property
        @functools.wraps(func)
        def wrapper(self):
            if not hasattr(self, attr_name):
                setattr(self, attr_name, func(self))
            return getattr(self, attr_name)
        
        return wrapper
    
    @staticmethod
    def lazy_property(func):
        """
        Property that is computed only when first accessed
        
        Args:
            func: Function to make into lazy property
            
        Returns:
            Lazy property descriptor
        """
        attr_name = f"_{func.__name__}_computed"
        
        @property
        @functools.wraps(func)
        def wrapper(self):
            if not hasattr(self, attr_name):
                print(f"Computing {func.__name__}...")
                result = func(self)
                setattr(self, attr_name, result)
                return result
            return getattr(self, attr_name)
        
        return wrapper
    
    @staticmethod
    def typed_property(expected_type):
        """
        Property with type checking
        
        Args:
            expected_type: Expected type for the property
            
        Returns:
            Property decorator function
        """
        def decorator(func):
            attr_name = f"_{func.__name__}_value"
            
            @property
            def getter(self):
                return getattr(self, attr_name, None)
            
            @getter.setter
            def setter(self, value):
                if not isinstance(value, expected_type):
                    raise TypeError(
                        f"{func.__name__} must be of type {expected_type.__name__}, "
                        f"got {type(value).__name__}"
                    )
                setattr(self, attr_name, value)
            
            return getter
        
        return decorator

# Example classes using decorators
@ClassDecorators.singleton
class DatabaseConnection:
    """Singleton database connection"""
    
    def __init__(self, host="localhost", port=5432):
        self.host = host
        self.port = port
        self.connected = False
        print(f"Creating database connection to {host}:{port}")
    
    def connect(self):
        self.connected = True
        return f"Connected to {self.host}:{self.port}"

@ClassDecorators.auto_repr
@ClassDecorators.track_instances
class Product:
    """Product class with automatic repr and instance tracking"""
    
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

@ClassDecorators.validate_attributes(
    age=lambda x: isinstance(x, int) and 0 <= x <= 150,
    email=lambda x: isinstance(x, str) and '@' in x,
    salary=lambda x: isinstance(x, (int, float)) and x >= 0
)
class Employee:
    """Employee class with attribute validation"""
    
    def __init__(self, name, age, email, salary):
        self.name = name
        self.age = age
        self.email = email
        self.salary = salary

class DataProcessor:
    """Class demonstrating property decorators"""
    
    def __init__(self, data):
        self.data = data
    
    @PropertyDecorators.cached_property
    def data_sum(self):
        """Expensive calculation that gets cached"""
        print("Computing sum (expensive operation)...")
        time.sleep(0.1)  # Simulate expensive computation
        return sum(self.data)
    
    @PropertyDecorators.lazy_property
    def data_statistics(self):
        """Lazy computation of statistics"""
        time.sleep(0.05)  # Simulate computation
        return {
            'count': len(self.data),
            'min': min(self.data),
            'max': max(self.data),
            'avg': sum(self.data) / len(self.data)
        }
    
    @PropertyDecorators.typed_property(str)
    def name(self):
        """Typed property for processor name"""
        pass

def test_class_decorators():
    """Test class decorator functionality"""
    
    print("=== Class Decorators Demo ===\n")
    
    # Test 1: Singleton pattern
    print("1. Singleton Pattern:")
    
    db1 = DatabaseConnection("server1", 5432)
    db2 = DatabaseConnection("server2", 3306)  # Should be same instance
    
    print(f"db1 is db2: {db1 is db2}")
    print(f"db1 connection: {db1.connect()}")
    print(f"db2 connection: {db2.connect()}")
    
    # Test 2: Auto repr and instance tracking
    print("\n2. Auto Repr and Instance Tracking:")
    
    p1 = Product("Laptop", 999.99, "Electronics")
    p2 = Product("Book", 19.99, "Education")
    p3 = Product("Coffee", 4.99, "Food")
    
    print(f"Product 1: {p1}")
    print(f"Product 2: {p2}")
    print(f"Total products created: {Product.instance_count()}")
    
    all_products = Product.get_instances()
    print(f"All products: {[str(p) for p in all_products]}")
    
    # Test 3: Attribute validation
    print("\n3. Attribute Validation:")
    
    try:
        emp1 = Employee("Alice", 30, "alice@company.com", 75000)
        print(f"Valid employee created: {emp1.name}")
        
        # This should work
        emp1.age = 35
        print(f"Age updated to: {emp1.age}")
        
        # This should fail
        emp1.age = -5
    except ValueError as e:
        print(f"Validation error (expected): {e}")
    
    try:
        # This should fail
        emp1.email = "invalid-email"
    except ValueError as e:
        print(f"Email validation error (expected): {e}")
    
    # Test 4: Property decorators
    print("\n4. Property Decorators:")
    
    processor = DataProcessor([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    
    # Test cached property
    print("First access to data_sum (computed):")
    print(f"Sum: {processor.data_sum}")
    
    print("Second access to data_sum (cached):")
    print(f"Sum: {processor.data_sum}")
    
    # Test lazy property
    print("\nAccessing lazy property:")
    print(f"Statistics: {processor.data_statistics}")
    
    # Test typed property
    print("\nTesting typed property:")
    processor.name = "Main Processor"
    print(f"Processor name: {processor.name}")
    
    try:
        processor.name = 123  # Should fail
    except TypeError as e:
        print(f"Type error (expected): {e}")

if __name__ == "__main__":
    test_class_decorators()
```

### Exercise 5: Real-World Generator and Decorator Applications

**Description**: Build practical applications combining generators and decorators for enterprise-level solutions

**Time Estimate**: 75-90 minutes

**Learning Goals**:
- Integrate generators and decorators in complex systems
- Build data processing frameworks
- Create monitoring and profiling systems
- Implement enterprise patterns with advanced Python features

```python
# enterprise_applications.py
import asyncio
import functools
import json
import logging
import random
import time
import threading
from collections import defaultdict, deque
from contextlib import contextmanager
from datetime import datetime, timedelta
from typing import Any, Callable, Dict, Generator, Iterator, List, Optional

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

class EnterpriseDataPipeline:
    """
    Enterprise-grade data processing pipeline using generators and decorators
    """
    
    def __init__(self, name: str):
        self.name = name
        self.logger = logging.getLogger(f"Pipeline.{name}")
        self.metrics = {
            'processed_count': 0,
            'error_count': 0,
            'processing_time': 0.0,
            'start_time': None
        }
    
    @staticmethod
    def monitor_performance(func: Callable) -> Callable:
        """Decorator to monitor pipeline performance"""
        @functools.wraps(func)
        def wrapper(self, *args, **kwargs):
            start_time = time.time()
            try:
                result = func(self, *args, **kwargs)
                self.metrics['processed_count'] += 1
                return result
            except Exception as e:
                self.metrics['error_count'] += 1
                self.logger.error(f"Error in {func.__name__}: {e}")
                raise
            finally:
                execution_time = time.time() - start_time
                self.metrics['processing_time'] += execution_time
        
        return wrapper
    
    @staticmethod
    def retry_on_failure(max_retries: int = 3, delay: float = 1.0):
        """Decorator for retry logic"""
        def decorator(func: Callable) -> Callable:
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                last_exception = None
                
                for attempt in range(max_retries + 1):
                    try:
                        return func(*args, **kwargs)
                    except Exception as e:
                        last_exception = e
                        if attempt < max_retries:
                            time.sleep(delay * (2 ** attempt))  # Exponential backoff
                            continue
                        else:
                            raise last_exception
                
                return None
            return wrapper
        return decorator
    
    def data_source_generator(self, source_type: str, count: int) -> Generator[Dict, None, None]:
        """
        Generate sample data from various sources
        
        Args:
            source_type: Type of data source ('api', 'database', 'file')
            count: Number of records to generate
            
        Yields:
            Dict: Data records
        """
        self.logger.info(f"Starting data generation from {source_type}")
        
        for i in range(count):
            # Simulate different data sources
            if source_type == 'api':
                yield {
                    'id': f"api_{i}",
                    'timestamp': datetime.now().isoformat(),
                    'source': 'external_api',
                    'data': random.randint(1, 1000),
                    'status': random.choice(['active', 'inactive', 'pending'])
                }
            elif source_type == 'database':
                yield {
                    'id': f"db_{i}",
                    'timestamp': datetime.now().isoformat(),
                    'source': 'internal_db',
                    'data': random.uniform(0, 100),
                    'category': random.choice(['A', 'B', 'C'])
                }
            elif source_type == 'file':
                yield {
                    'id': f"file_{i}",
                    'timestamp': datetime.now().isoformat(),
                    'source': 'file_system',
                    'data': f"content_{i}",
                    'size': random.randint(100, 10000)
                }
            
            # Simulate processing delay
            time.sleep(0.001)
    
    @monitor_performance
    def data_transformer_generator(self, data_stream: Iterator[Dict]) -> Generator[Dict, None, None]:
        """
        Transform data stream with business logic
        
        Args:
            data_stream: Input data stream
            
        Yields:
            Dict: Transformed data records
        """
        for record in data_stream:
            try:
                # Apply transformations based on source type
                transformed_record = record.copy()
                
                if record['source'] == 'external_api':
                    transformed_record['data_normalized'] = record['data'] / 1000.0
                    transformed_record['priority'] = 'high' if record['data'] > 500 else 'low'
                
                elif record['source'] == 'internal_db':
                    transformed_record['data_rounded'] = round(record['data'], 2)
                    transformed_record['tier'] = (
                        'premium' if record['data'] > 75 else
                        'standard' if record['data'] > 25 else 'basic'
                    )
                
                elif record['source'] == 'file_system':
                    transformed_record['size_category'] = (
                        'large' if record['size'] > 5000 else
                        'medium' if record['size'] > 1000 else 'small'
                    )
                
                transformed_record['processed_at'] = datetime.now().isoformat()
                transformed_record['pipeline'] = self.name
                
                yield transformed_record
                
            except Exception as e:
                self.logger.error(f"Error transforming record {record.get('id', 'unknown')}: {e}")
                continue
    
    @monitor_performance
    def data_validator_generator(self, data_stream: Iterator[Dict]) -> Generator[Dict, None, None]:
        """
        Validate data stream and filter invalid records
        
        Args:
            data_stream: Input data stream
            
        Yields:
            Dict: Valid data records
        """
        validation_rules = {
            'id': lambda x: isinstance(x, str) and len(x) > 0,
            'timestamp': lambda x: isinstance(x, str),
            'source': lambda x: x in ['external_api', 'internal_db', 'file_system']
        }
        
        for record in data_stream:
            is_valid = True
            validation_errors = []
            
            # Apply validation rules
            for field, rule in validation_rules.items():
                if field not in record or not rule(record[field]):
                    is_valid = False
                    validation_errors.append(f"Invalid {field}")
            
            if is_valid:
                yield record
            else:
                self.logger.warning(
                    f"Invalid record {record.get('id', 'unknown')}: {validation_errors}"
                )
    
    @retry_on_failure(max_retries=2, delay=0.5)
    def data_aggregator_generator(self, data_stream: Iterator[Dict], 
                                batch_size: int = 10) -> Generator[List[Dict], None, None]:
        """
        Aggregate data into batches for efficient processing
        
        Args:
            data_stream: Input data stream
            batch_size: Number of records per batch
            
        Yields:
            List[Dict]: Batches of aggregated records
        """
        batch = []
        batch_stats = {
            'total_records': 0,
            'start_time': datetime.now(),
            'sources': defaultdict(int)
        }
        
        for record in data_stream:
            batch.append(record)
            batch_stats['total_records'] += 1
            batch_stats['sources'][record['source']] += 1
            
            if len(batch) >= batch_size:
                batch_with_stats = {
                    'batch_id': f"batch_{int(time.time() * 1000)}",
                    'records': batch,
                    'stats': dict(batch_stats),
                    'batch_size': len(batch)
                }
                
                yield batch_with_stats
                
                # Reset for next batch
                batch = []
                batch_stats = {
                    'total_records': 0,
                    'start_time': datetime.now(),
                    'sources': defaultdict(int)
                }
        
        # Yield final partial batch if any
        if batch:
            batch_with_stats = {
                'batch_id': f"batch_{int(time.time() * 1000)}_final",
                'records': batch,
                'stats': dict(batch_stats),
                'batch_size': len(batch)
            }
            yield batch_with_stats
    
    def process_pipeline(self, source_type: str, record_count: int, batch_size: int = 10):
        """
        Execute the complete data processing pipeline
        
        Args:
            source_type: Type of data source
            record_count: Number of records to process
            batch_size: Batch size for aggregation
        """
        self.metrics['start_time'] = datetime.now()
        self.logger.info(f"Starting pipeline {self.name}")
        
        try:
            # Create data processing pipeline
            data_source = self.data_source_generator(source_type, record_count)
            transformed_data = self.data_transformer_generator(data_source)
            validated_data = self.data_validator_generator(transformed_data)
            aggregated_data = self.data_aggregator_generator(validated_data, batch_size)
            
            # Process batches
            batch_count = 0
            for batch in aggregated_data:
                batch_count += 1
                self.logger.info(
                    f"Processed batch {batch_count}: {batch['batch_size']} records, "
                    f"Sources: {batch['stats']['sources']}"
                )
                
                # Simulate batch processing (e.g., database insertion)
                time.sleep(0.1)
            
            self.logger.info(f"Pipeline {self.name} completed successfully")
            
        except Exception as e:
            self.logger.error(f"Pipeline {self.name} failed: {e}")
            raise
        
        finally:
            end_time = datetime.now()
            total_time = (end_time - self.metrics['start_time']).total_seconds()
            
            self.logger.info(
                f"Pipeline {self.name} metrics: "
                f"Processed: {self.metrics['processed_count']}, "
                f"Errors: {self.metrics['error_count']}, "
                f"Total time: {total_time:.2f}s"
            )
    
    def get_metrics(self) -> Dict:
        """Get pipeline performance metrics"""
        return self.metrics.copy()

class MonitoringDecorators:
    """
    Advanced monitoring and profiling decorators
    """
    
    @staticmethod
    def performance_profiler(include_memory=False):
        """
        Comprehensive performance profiling decorator
        
        Args:
            include_memory: Whether to include memory profiling
            
        Returns:
            Decorator function
        """
        def decorator(func: Callable) -> Callable:
            if not hasattr(func, '_performance_data'):
                func._performance_data = {
                    'call_count': 0,
                    'total_time': 0.0,
                    'min_time': float('inf'),
                    'max_time': 0.0,
                    'memory_usage': []
                }
            
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                import psutil
                import os
                
                # Get memory before
                if include_memory:
                    process = psutil.Process(os.getpid())
                    memory_before = process.memory_info().rss / 1024 / 1024  # MB
                
                start_time = time.time()
                result = func(*args, **kwargs)
                end_time = time.time()
                
                execution_time = end_time - start_time
                
                # Update performance data
                func._performance_data['call_count'] += 1
                func._performance_data['total_time'] += execution_time
                func._performance_data['min_time'] = min(
                    func._performance_data['min_time'], execution_time
                )
                func._performance_data['max_time'] = max(
                    func._performance_data['max_time'], execution_time
                )
                
                if include_memory:
                    memory_after = process.memory_info().rss / 1024 / 1024  # MB
                    memory_delta = memory_after - memory_before
                    func._performance_data['memory_usage'].append(memory_delta)
                
                return result
            
            def get_performance_summary():
                data = func._performance_data
                avg_time = data['total_time'] / data['call_count'] if data['call_count'] > 0 else 0
                
                summary = f"""
Performance Summary for {func.__name__}:
  Call count: {data['call_count']}
  Total time: {data['total_time']:.4f}s
  Average time: {avg_time:.4f}s
  Min time: {data['min_time']:.4f}s
  Max time: {data['max_time']:.4f}s
                """.strip()
                
                if include_memory and data['memory_usage']:
                    avg_memory = sum(data['memory_usage']) / len(data['memory_usage'])
                    summary += f"\n  Average memory delta: {avg_memory:.2f} MB"
                
                return summary
            
            wrapper.get_performance_summary = get_performance_summary
            wrapper._performance_data = func._performance_data
            
            return wrapper
        return decorator
    
    @staticmethod
    def alert_on_threshold(time_threshold=1.0, memory_threshold=100):
        """
        Alert when function exceeds performance thresholds
        
        Args:
            time_threshold: Time threshold in seconds
            memory_threshold: Memory threshold in MB
            
        Returns:
            Decorator function
        """
        def decorator(func: Callable) -> Callable:
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                import psutil
                import os
                
                process = psutil.Process(os.getpid())
                memory_before = process.memory_info().rss / 1024 / 1024  # MB
                
                start_time = time.time()
                result = func(*args, **kwargs)
                end_time = time.time()
                
                execution_time = end_time - start_time
                memory_after = process.memory_info().rss / 1024 / 1024  # MB
                memory_delta = memory_after - memory_before
                
                # Check thresholds and alert
                if execution_time > time_threshold:
                    print(
                        f"🚨 PERFORMANCE ALERT: {func.__name__} took {execution_time:.4f}s "
                        f"(threshold: {time_threshold}s)"
                    )
                
                if memory_delta > memory_threshold:
                    print(
                        f"🚨 MEMORY ALERT: {func.__name__} used {memory_delta:.2f}MB "
                        f"(threshold: {memory_threshold}MB)"
                    )
                
                return result
            
            return wrapper
        return decorator

# Example enterprise application
def test_enterprise_applications():
    """Test enterprise-level applications"""
    
    print("=== Enterprise Data Pipeline Demo ===\n")
    
    # Test 1: Data pipeline with monitoring
    print("1. Running Data Processing Pipeline:")
    
    pipeline = EnterpriseDataPipeline("CustomerAnalytics")
    
    # Process different data sources
    pipeline.process_pipeline('api', 50, batch_size=15)
    pipeline.process_pipeline('database', 30, batch_size=10)
    
    print(f"\nPipeline metrics: {pipeline.get_metrics()}")
    
    # Test 2: Performance monitoring decorators
    print("\n2. Performance Monitoring Decorators:")
    
    @MonitoringDecorators.performance_profiler(include_memory=True)
    @MonitoringDecorators.alert_on_threshold(time_threshold=0.1, memory_threshold=10)
    def data_processing_task(size):
        """Simulate data processing task"""
        data = [random.randint(1, 1000) for _ in range(size)]
        
        # Simulate various operations
        result = {
            'sum': sum(data),
            'avg': sum(data) / len(data),
            'max': max(data),
            'min': min(data),
            'sorted': sorted(data)[:10]  # Top 10
        }
        
        time.sleep(0.05)  # Simulate processing time
        return result
    
    # Run multiple times to gather statistics
    for i in range(5):
        size = 1000 * (i + 1)
        result = data_processing_task(size)
        print(f"  Task {i+1} completed for size {size}")
    
    print("\n" + data_processing_task.get_performance_summary())
    
    # Test 3: Generator-based log processing
    print("\n3. Generator-based Log Processing:")
    
    def log_entry_generator(count):
        """Generate sample log entries"""
        levels = ['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']
        
        for i in range(count):
            yield {
                'timestamp': datetime.now().isoformat(),
                'level': random.choice(levels),
                'message': f"Log entry {i}: Something happened",
                'module': f"module_{random.randint(1, 5)}",
                'user_id': random.randint(1000, 9999)
            }
    
    def error_filter_generator(log_stream):
        """Filter error-level logs"""
        return (log for log in log_stream if log['level'] in ['ERROR', 'CRITICAL'])
    
    def log_aggregator_generator(log_stream, window_size=10):
        """Aggregate logs by module"""
        window = []
        
        for log in log_stream:
            window.append(log)
            
            if len(window) >= window_size:
                # Aggregate by module
                module_stats = defaultdict(int)
                for log_entry in window:
                    module_stats[log_entry['module']] += 1
                
                yield {
                    'window_start': window[0]['timestamp'],
                    'window_end': window[-1]['timestamp'],
                    'total_errors': len(window),
                    'module_breakdown': dict(module_stats)
                }
                
                window = []
    
    # Process logs with generator pipeline
    logs = log_entry_generator(100)
    error_logs = error_filter_generator(logs)
    aggregated_errors = log_aggregator_generator(error_logs, window_size=5)
    
    print("Error log analysis:")
    for i, analysis in enumerate(aggregated_errors):
        print(f"  Window {i+1}: {analysis['total_errors']} errors, "
              f"Modules: {analysis['module_breakdown']}")
        if i >= 2:  # Show first 3 windows only
            break

if __name__ == "__main__":
    test_enterprise_applications()
```

---

## ✅ Verification Tests

Run the following comprehensive tests to verify your implementation:

### Test 1: Generator Functions Verification

**Type**: comprehensive_test | **Points**: 25

```python
import unittest
import sys
import time
from memory_profiler import profile

class TestGeneratorFunctions(unittest.TestCase):
    
    def test_basic_generator_creation(self):
        """Test basic generator function creation and behavior"""
        def simple_generator(n):
            for i in range(n):
                yield i
        
        gen = simple_generator(5)
        self.assertEqual(str(type(gen)), "<class 'generator'>")
        
        # Test generator values
        values = list(gen)
        self.assertEqual(values, [0, 1, 2, 3, 4])
        
        # Test generator exhaustion
        values_again = list(gen)
        self.assertEqual(values_again, [])
    
    def test_generator_state_maintenance(self):
        """Test that generators maintain state between yields"""
        def stateful_generator():
            count = 0
            while count < 3:
                received = yield count
                if received is not None:
                    count += received
                else:
                    count += 1
        
        gen = stateful_generator()
        self.assertEqual(next(gen), 0)
        self.assertEqual(gen.send(2), 2)
        self.assertEqual(gen.send(1), 3)
    
    def test_memory_efficiency(self):
        """Test memory efficiency of generators vs lists"""
        def list_creator(n):
            return [x for x in range(n)]
        
        def generator_creator(n):
            return (x for x in range(n))
        
        n = 100000
        
        big_list = list_creator(n)
        big_gen = generator_creator(n)
        
        list_size = sys.getsizeof(big_list)
        gen_size = sys.getsizeof(big_gen)
        
        # Generator should use significantly less memory
        self.assertLess(gen_size, list_size / 100)
    
    def test_generator_pipeline(self):
        """Test chaining generators in a pipeline"""
        def data_source():
            for i in range(10):
                yield i
        
        def doubler(data):
            for item in data:
                yield item * 2
        
        def filter_even(data):
            for item in data:
                if item % 4 == 0:  # Even when doubled
                    yield item
        
        pipeline = filter_even(doubler(data_source()))
        result = list(pipeline)
        expected = [0, 4, 8, 12, 16]  # 0*2, 2*2, 4*2, 6*2, 8*2
        self.assertEqual(result, expected)
    
    def test_infinite_generator(self):
        """Test infinite generator with proper termination"""
        def fibonacci():
            a, b = 0, 1
            while True:
                yield a
                a, b = b, a + b
        
        fib_gen = fibonacci()
        first_10 = []
        for _ in range(10):
            first_10.append(next(fib_gen))
        
        expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        self.assertEqual(first_10, expected)

### Test 2: Decorator Functions Verification

**Type**: comprehensive_test | **Points**: 25

```python
class TestDecoratorFunctions(unittest.TestCase):
    
    def test_basic_decorator(self):
        """Test basic decorator functionality"""
        call_count = {'count': 0}
        
        def counter_decorator(func):
            def wrapper(*args, **kwargs):
                call_count['count'] += 1
                return func(*args, **kwargs)
            return wrapper
        
        @counter_decorator
        def test_function():
            return "called"
        
        self.assertEqual(test_function(), "called")
        self.assertEqual(call_count['count'], 1)
        
        test_function()
        self.assertEqual(call_count['count'], 2)
    
    def test_parameterized_decorator(self):
        """Test decorator with parameters"""
        def repeat_decorator(times):
            def decorator(func):
                def wrapper(*args, **kwargs):
                    results = []
                    for _ in range(times):
                        results.append(func(*args, **kwargs))
                    return results
                return wrapper
            return decorator
        
        @repeat_decorator(3)
        def get_number():
            return 42
        
        result = get_number()
        self.assertEqual(result, [42, 42, 42])
    
    def test_decorator_preserves_metadata(self):
        """Test that decorators preserve function metadata"""
        import functools
        
        def metadata_preserving_decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                return func(*args, **kwargs)
            return wrapper
        
        @metadata_preserving_decorator
        def example_function():
            """This is an example function"""
            return "example"
        
        self.assertEqual(example_function.__name__, "example_function")
        self.assertEqual(example_function.__doc__, "This is an example function")
    
    def test_class_decorator(self):
        """Test class decorator functionality"""
        def add_method_decorator(cls):
            def new_method(self):
                return f"Added method called on {self.__class__.__name__}"
            
            cls.added_method = new_method
            return cls
        
        @add_method_decorator
        class TestClass:
            def __init__(self, name):
                self.name = name
        
        obj = TestClass("test")
        self.assertTrue(hasattr(obj, 'added_method'))
        self.assertIn("Added method called on TestClass", obj.added_method())
    
    def test_property_decorator(self):
        """Test property decorator patterns"""
        class TestClass:
            def __init__(self):
                self._value = None
                self._computed = False
            
            @property
            def lazy_value(self):
                if not self._computed:
                    self._value = "computed"
                    self._computed = True
                return self._value
        
        obj = TestClass()
        self.assertFalse(obj._computed)
        
        value = obj.lazy_value
        self.assertEqual(value, "computed")
        self.assertTrue(obj._computed)

### Test 3: Generator Expressions Verification

**Type**: comprehensive_test | **Points**: 20

```python
class TestGeneratorExpressions(unittest.TestCase):
    
    def test_basic_generator_expression(self):
        """Test basic generator expression syntax"""
        gen_expr = (x**2 for x in range(5))
        result = list(gen_expr)
        expected = [0, 1, 4, 9, 16]
        self.assertEqual(result, expected)
    
    def test_filtered_generator_expression(self):
        """Test generator expressions with filtering"""
        gen_expr = (x for x in range(20) if x % 3 == 0)
        result = list(gen_expr)
        expected = [0, 3, 6, 9, 12, 15, 18]
        self.assertEqual(result, expected)
    
    def test_nested_generator_expression(self):
        """Test nested generator expressions"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        flattened = (item for row in matrix for item in row)
        result = list(flattened)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        self.assertEqual(result, expected)
    
    def test_generator_expression_performance(self):
        """Test performance characteristics of generator expressions"""
        # Large dataset that would consume significant memory as list
        large_gen = (x for x in range(1000000))
        
        # Should be able to process without memory issues
        first_100_sum = sum(x for x, _ in zip(large_gen, range(100)))
        expected_sum = sum(range(100))  # 0 + 1 + ... + 99
        self.assertEqual(first_100_sum, expected_sum)

### Test 4: Integration Test

**Type**: integration_test | **Points**: 30

```python
class TestGeneratorDecoratorIntegration(unittest.TestCase):
    
    def test_decorated_generator_function(self):
        """Test decorators applied to generator functions"""
        def logging_decorator(func):
            def wrapper(*args, **kwargs):
                print(f"Calling generator: {func.__name__}")
                return func(*args, **kwargs)
            return wrapper
        
        @logging_decorator
        def logged_generator(n):
            for i in range(n):
                yield i * 2
        
        gen = logged_generator(3)
        result = list(gen)
        self.assertEqual(result, [0, 2, 4])
    
    def test_generator_with_retry_decorator(self):
        """Test generator with error handling decorator"""
        import random
        
        def retry_decorator(max_attempts=3):
            def decorator(func):
                def wrapper(*args, **kwargs):
                    for attempt in range(max_attempts):
                        try:
                            return func(*args, **kwargs)
                        except Exception as e:
                            if attempt == max_attempts - 1:
                                raise e
                return wrapper
            return decorator
        
        @retry_decorator(max_attempts=2)
        def unreliable_generator():
            # Simulate 50% failure rate
            if random.random() > 0.5:
                raise ValueError("Random failure")
            
            for i in range(3):
                yield i
        
        # Test should eventually succeed or raise after retries
        try:
            gen = unreliable_generator()
            result = list(gen)
            self.assertIsInstance(result, list)
        except ValueError:
            # Expected if all retries failed
            pass
    
    def test_data_processing_pipeline(self):
        """Test complete data processing pipeline"""
        def timing_decorator(func):
            import time
            def wrapper(*args, **kwargs):
                start = time.time()
                result = func(*args, **kwargs)
                end = time.time()
                print(f"{func.__name__} took {end - start:.4f} seconds")
                return result
            return wrapper
        
        @timing_decorator
        def data_source(count):
            for i in range(count):
                yield {'id': i, 'value': i * 10}
        
        @timing_decorator
        def data_transformer(data_stream):
            for record in data_stream:
                record['processed'] = True
                record['doubled_value'] = record['value'] * 2
                yield record
        
        @timing_decorator
        def data_aggregator(data_stream, batch_size):
            batch = []
            for record in data_stream:
                batch.append(record)
                if len(batch) >= batch_size:
                    yield batch
                    batch = []
            if batch:
                yield batch
        
        # Execute pipeline
        source = data_source(10)
        transformed = data_transformer(source)
        batches = data_aggregator(transformed, 3)
        
        all_records = []
        batch_count = 0
        for batch in batches:
            batch_count += 1
            all_records.extend(batch)
        
        self.assertEqual(len(all_records), 10)
        self.assertGreaterEqual(batch_count, 3)  # At least 3 batches for 10 records
        
        # Verify transformations
        first_record = all_records[0]
        self.assertTrue(first_record['processed'])
        self.assertEqual(first_record['doubled_value'], first_record['value'] * 2)

if __name__ == "__main__":
    # Run all tests
    unittest.main(verbosity=2)
```

**Expected Results**: 
- All generator function tests pass with proper memory efficiency
- All decorator tests pass with correct functionality preservation
- Generator expressions work correctly with filtering and nesting
- Integration tests demonstrate proper combination of generators and decorators

---

## 🏆 Advanced Challenge: Enterprise Data Processing Framework

**Challenge Description**: Build a comprehensive enterprise data processing framework that combines generators and decorators to create a scalable, monitorable, and resilient data pipeline system.

**Estimated Time**: 2-3 hours

**Business Scenario**: 
You're tasked with building a data processing framework for a financial services company that needs to process millions of transactions daily. The system must be memory-efficient, fault-tolerant, and provide comprehensive monitoring and alerting capabilities.

### Challenge Requirements

#### Core Functionality
1. **Multi-Source Data Ingestion**: Support APIs, databases, file systems, and real-time streams
2. **Configurable Processing Pipeline**: Pluggable data transformers and validators
3. **Fault Tolerance**: Automatic retry mechanisms and circuit breaker patterns
4. **Performance Monitoring**: Real-time metrics collection and alerting
5. **Memory Efficiency**: Handle large datasets without memory overflow

#### Technical Specifications

```python
# challenge_solution.py
import asyncio
import functools
import json
import logging
import random
import threading
import time
from abc import ABC, abstractmethod
from collections import defaultdict, deque
from contextlib import contextmanager
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import Enum
from typing import Any, Callable, Dict, Generator, Iterator, List, Optional, Protocol
import queue

# Configure enterprise logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('data_processing.log'),
        logging.StreamHandler()
    ]
)

class ProcessingStatus(Enum):
    """Pipeline processing status enumeration"""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    PAUSED = "paused"

@dataclass
class ProcessingMetrics:
    """Comprehensive processing metrics"""
    pipeline_id: str
    start_time: datetime
    end_time: Optional[datetime] = None
    records_processed: int = 0
    records_failed: int = 0
    processing_rate: float = 0.0
    memory_usage_mb: float = 0.0
    error_rate: float = 0.0
    status: ProcessingStatus = ProcessingStatus.PENDING
    
    def calculate_duration(self) -> timedelta:
        end = self.end_time or datetime.now()
        return end - self.start_time
    
    def calculate_rate(self) -> float:
        duration = self.calculate_duration().total_seconds()
        return self.records_processed / duration if duration > 0 else 0.0

class EnterpriseDecorators:
    """
    Enterprise-grade decorators for data processing framework
    """
    
    @staticmethod
    def circuit_breaker(failure_threshold: int = 5, recovery_timeout: int = 60, 
                       half_open_max_calls: int = 3):
        """
        Advanced circuit breaker with half-open state
        
        Args:
            failure_threshold: Consecutive failures before opening
            recovery_timeout: Seconds before attempting recovery
            half_open_max_calls: Max calls allowed in half-open state
        """
        def decorator(func: Callable) -> Callable:
            state = {
                'failure_count': 0,
                'last_failure_time': None,
                'state': 'CLOSED',  # CLOSED, OPEN, HALF_OPEN
                'half_open_calls': 0,
                'success_count': 0
            }
            lock = threading.Lock()
            
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                with lock:
                    current_time = time.time()
                    
                    # Check if we should move from OPEN to HALF_OPEN
                    if (state['state'] == 'OPEN' and 
                        state['last_failure_time'] and
                        current_time - state['last_failure_time'] > recovery_timeout):
                        state['state'] = 'HALF_OPEN'
                        state['half_open_calls'] = 0
                        state['success_count'] = 0
                        logging.info(f"Circuit breaker for {func.__name__} moved to HALF_OPEN")
                    
                    # Reject calls if circuit is OPEN
                    if state['state'] == 'OPEN':
                        raise Exception(f"Circuit breaker OPEN for {func.__name__}")
                    
                    # Limit calls in HALF_OPEN state
                    if (state['state'] == 'HALF_OPEN' and 
                        state['half_open_calls'] >= half_open_max_calls):
                        raise Exception(f"Circuit breaker HALF_OPEN limit exceeded for {func.__name__}")
                
                try:
                    if state['state'] == 'HALF_OPEN':
                        state['half_open_calls'] += 1
                    
                    result = func(*args, **kwargs)
                    
                    # Success handling
                    with lock:
                        if state['state'] == 'HALF_OPEN':
                            state['success_count'] += 1
                            if state['success_count'] >= half_open_max_calls:
                                state['state'] = 'CLOSED'
                                state['failure_count'] = 0
                                logging.info(f"Circuit breaker for {func.__name__} CLOSED (recovered)")
                        elif state['state'] == 'CLOSED':
                            state['failure_count'] = 0
                    
                    return result
                    
                except Exception as e:
                    with lock:
                        state['failure_count'] += 1
                        state['last_failure_time'] = current_time
                        
                        if state['failure_count'] >= failure_threshold:
                            state['state'] = 'OPEN'
                            logging.error(
                                f"Circuit breaker OPENED for {func.__name__} "
                                f"(failures: {state['failure_count']})"
                            )
                    
                    raise e
            
            wrapper.get_circuit_state = lambda: state.copy()
            return wrapper
        return decorator
    
    @staticmethod
    def adaptive_retry(max_attempts: int = 3, base_delay: float = 1.0, 
                      max_delay: float = 60.0, backoff_multiplier: float = 2.0):
        """
        Adaptive retry with exponential backoff and jitter
        
        Args:
            max_attempts: Maximum retry attempts
            base_delay: Initial delay in seconds
            max_delay: Maximum delay between retries
            backoff_multiplier: Exponential backoff multiplier
        """
        def decorator(func: Callable) -> Callable:
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                last_exception = None
                
                for attempt in range(max_attempts):
                    try:
                        return func(*args, **kwargs)
                    except Exception as e:
                        last_exception = e
                        
                        if attempt < max_attempts - 1:
                            # Calculate delay with exponential backoff and jitter
                            delay = min(
                                base_delay * (backoff_multiplier ** attempt),
                                max_delay
                            )
                            # Add jitter (±25% of delay)
                            jitter = delay * 0.25 * (random.random() - 0.5)
                            actual_delay = delay + jitter
                            
                            logging.warning(
                                f"Attempt {attempt + 1} failed for {func.__name__}: {e}. "
                                f"Retrying in {actual_delay:.2f}s"
                            )
                            time.sleep(actual_delay)
                        else:
                            logging.error(
                                f"All {max_attempts} attempts failed for {func.__name__}"
                            )
                
                raise last_exception
            
            return wrapper
        return decorator
    
    @staticmethod
    def performance_monitor(alert_threshold_seconds: float = 5.0):
        """
        Comprehensive performance monitoring with alerting
        
        Args:
            alert_threshold_seconds: Performance threshold for alerts
        """
        def decorator(func: Callable) -> Callable:
            if not hasattr(func, '_perf_stats'):
                func._perf_stats = {
                    'total_calls': 0,
                    'total_time': 0.0,
                    'min_time': float('inf'),
                    'max_time': 0.0,
                    'recent_times': deque(maxlen=100),
                    'error_count': 0,
                    'last_alert_time': 0
                }
            
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                import psutil
                import os
                
                process = psutil.Process(os.getpid())
                memory_before = process.memory_info().rss / 1024 / 1024
                
                start_time = time.time()
                try:
                    result = func(*args, **kwargs)
                    execution_time = time.time() - start_time
                    
                    # Update statistics
                    stats = func._perf_stats
                    stats['total_calls'] += 1
                    stats['total_time'] += execution_time
                    stats['min_time'] = min(stats['min_time'], execution_time)
                    stats['max_time'] = max(stats['max_time'], execution_time)
                    stats['recent_times'].append(execution_time)
                    
                    # Check for performance alerts
                    current_time = time.time()
                    if (execution_time > alert_threshold_seconds and 
                        current_time - stats['last_alert_time'] > 60):  # Throttle alerts
                        
                        memory_after = process.memory_info().rss / 1024 / 1024
                        memory_delta = memory_after - memory_before
                        
                        logging.warning(
                            f"🚨 PERFORMANCE ALERT: {func.__name__} took {execution_time:.4f}s "
                            f"(threshold: {alert_threshold_seconds}s), "
                            f"Memory delta: {memory_delta:.2f}MB"
                        )
                        stats['last_alert_time'] = current_time
                    
                    return result
                    
                except Exception as e:
                    execution_time = time.time() - start_time
                    func._perf_stats['error_count'] += 1
                    
                    logging.error(
                        f"Error in {func.__name__} after {execution_time:.4f}s: {e}"
                    )
                    raise
            
            def get_performance_report():
                stats = func._perf_stats
                if stats['total_calls'] == 0:
                    return f"No performance data for {func.__name__}"
                
                avg_time = stats['total_time'] / stats['total_calls']
                recent_avg = sum(stats['recent_times']) / len(stats['recent_times']) if stats['recent_times'] else 0
                error_rate = (stats['error_count'] / stats['total_calls']) * 100
                
                return f"""
Performance Report for {func.__name__}:
  Total calls: {stats['total_calls']}
  Total time: {stats['total_time']:.4f}s
  Average time: {avg_time:.4f}s
  Recent average (last 100): {recent_avg:.4f}s
  Min time: {stats['min_time']:.4f}s
  Max time: {stats['max_time']:.4f}s
  Error rate: {error_rate:.2f}%
                """.strip()
            
            wrapper.get_performance_report = get_performance_report
            return wrapper
        return decorator

class DataSource(ABC):
    """Abstract base class for data sources"""
    
    @abstractmethod
    def generate_data(self, count: int) -> Generator[Dict[str, Any], None, None]:
        """Generate data from source"""
        pass

class APIDataSource(DataSource):
    """Simulated API data source"""
    
    def __init__(self, endpoint: str, rate_limit: float = 0.1):
        self.endpoint = endpoint
        self.rate_limit = rate_limit
    
    @EnterpriseDecorators.circuit_breaker(failure_threshold=3, recovery_timeout=30)
    @EnterpriseDecorators.adaptive_retry(max_attempts=3)
    def generate_data(self, count: int) -> Generator[Dict[str, Any], None, None]:
        """Generate API data with rate limiting and fault tolerance"""
        for i in range(count):
            # Simulate API rate limiting
            time.sleep(self.rate_limit)
            
            # Simulate occasional API failures
            if random.random() < 0.05:  # 5% failure rate
                raise ConnectionError(f"API {self.endpoint} temporarily unavailable")
            
            yield {
                'source': 'api',
                'endpoint': self.endpoint,
                'id': f"api_{i}",
                'timestamp': datetime.now().isoformat(),
                'data': {
                    'transaction_id': f"txn_{random.randint(100000, 999999)}",
                    'amount': round(random.uniform(10.0, 10000.0), 2),
                    'currency': random.choice(['USD', 'EUR', 'GBP', 'JPY']),
                    'merchant': f"merchant_{random.randint(1, 1000)}",
                    'category': random.choice(['retail', 'restaurant', 'gas', 'online'])
                }
            }

class DatabaseDataSource(DataSource):
    """Simulated database data source"""
    
    def __init__(self, connection_string: str, batch_size: int = 100):
        self.connection_string = connection_string
        self.batch_size = batch_size
    
    @EnterpriseDecorators.performance_monitor(alert_threshold_seconds=2.0)
    def generate_data(self, count: int) -> Generator[Dict[str, Any], None, None]:
        """Generate database data in batches"""
        
        batches = (count + self.batch_size - 1) // self.batch_size
        
        for batch_num in range(batches):
            # Simulate database query delay
            time.sleep(0.05)
            
            batch_start = batch_num * self.batch_size
            batch_end = min(batch_start + self.batch_size, count)
            
            for i in range(batch_start, batch_end):
                yield {
                    'source': 'database',
                    'connection': self.connection_string,
                    'id': f"db_{i}",
                    'timestamp': datetime.now().isoformat(),
                    'data': {
                        'user_id': random.randint(1000, 9999),
                        'account_balance': round(random.uniform(100.0, 50000.0), 2),
                        'account_type': random.choice(['checking', 'savings', 'credit']),
                        'last_activity': (datetime.now() - timedelta(days=random.randint(0, 30))).isoformat()
                    }
                }

class EnterpriseDataPipeline:
    """
    Enterprise data processing pipeline with comprehensive monitoring
    """
    
    def __init__(self, pipeline_id: str, config: Dict[str, Any]):
        self.pipeline_id = pipeline_id
        self.config = config
        self.logger = logging.getLogger(f"Pipeline.{pipeline_id}")
        self.metrics = ProcessingMetrics(pipeline_id, datetime.now())
        self.data_sources: List[DataSource] = []
        self.processors: List[Callable] = []
        self.validators: List[Callable] = []
        self._stop_event = threading.Event()
    
    def add_data_source(self, source: DataSource):
        """Add data source to pipeline"""
        self.data_sources.append(source)
    
    def add_processor(self, processor: Callable):
        """Add data processor to pipeline"""
        self.processors.append(processor)
    
    def add_validator(self, validator: Callable):
        """Add data validator to pipeline"""
        self.validators.append(validator)
    
    @EnterpriseDecorators.performance_monitor(alert_threshold_seconds=10.0)
    def data_ingestion_generator(self) -> Generator[Dict[str, Any], None, None]:
        """
        Ingest data from all configured sources
        
        Yields:
            Dict: Raw data records from sources
        """
        self.logger.info(f"Starting data ingestion for pipeline {self.pipeline_id}")
        
        for source in self.data_sources:
            source_count = self.config.get('records_per_source', 100)
            
            try:
                for record in source.generate_data(source_count):
                    if self._stop_event.is_set():
                        break
                    
                    record['ingestion_timestamp'] = datetime.now().isoformat()
                    record['pipeline_id'] = self.pipeline_id
                    yield record
                    
            except Exception as e:
                self.logger.error(f"Error in data source {type(source).__name__}: {e}")
                self.metrics.records_failed += 1
                continue
    
    @EnterpriseDecorators.adaptive_retry(max_attempts=2)
    def data_processing_generator(self, data_stream: Iterator[Dict[str, Any]]) -> Generator[Dict[str, Any], None, None]:
        """
        Process data through configured processors
        
        Args:
            data_stream: Input data stream
            
        Yields:
            Dict: Processed data records
        """
        for record in data_stream:
            if self._stop_event.is_set():
                break
            
            try:
                processed_record = record.copy()
                
                # Apply all processors in sequence
                for processor in self.processors:
                    processed_record = processor(processed_record)
                
                processed_record['processing_timestamp'] = datetime.now().isoformat()
                self.metrics.records_processed += 1
                
                yield processed_record
                
            except Exception as e:
                self.logger.error(f"Error processing record {record.get('id', 'unknown')}: {e}")
                self.metrics.records_failed += 1
                continue
    
    def data_validation_generator(self, data_stream: Iterator[Dict[str, Any]]) -> Generator[Dict[str, Any], None, None]:
        """
        Validate data through configured validators
        
        Args:
            data_stream: Input data stream
            
        Yields:
            Dict: Validated data records
        """
        for record in data_stream:
            if self._stop_event.is_set():
                break
            
            is_valid = True
            validation_errors = []
            
            # Apply all validators
            for validator in self.validators:
                try:
                    if not validator(record):
                        is_valid = False
                        validation_errors.append(f"Failed {validator.__name__}")
                except Exception as e:
                    is_valid = False
                    validation_errors.append(f"Validator error: {e}")
            
            if is_valid:
                record['validation_timestamp'] = datetime.now().isoformat()
                record['validation_status'] = 'passed'
                yield record
            else:
                self.logger.warning(
                    f"Record {record.get('id', 'unknown')} failed validation: {validation_errors}"
                )
                self.metrics.records_failed += 1
    
    def data_output_generator(self, data_stream: Iterator[Dict[str, Any]], 
                            batch_size: int = 50) -> Generator[List[Dict[str, Any]], None, None]:
        """
        Batch data for output processing
        
        Args:
            data_stream: Input data stream
            batch_size: Number of records per batch
            
        Yields:
            List[Dict]: Batches of validated records
        """
        batch = []
        batch_metadata = {
            'batch_start_time': datetime.now(),
            'pipeline_id': self.pipeline_id
        }
        
        for record in data_stream:
            if self._stop_event.is_set():
                break
            
            batch.append(record)
            
            if len(batch) >= batch_size:
                batch_with_metadata = {
                    'batch_id': f"{self.pipeline_id}_{int(time.time() * 1000)}",
                    'metadata': batch_metadata,
                    'records': batch,
                    'record_count': len(batch)
                }
                
                yield batch_with_metadata
                
                # Reset batch
                batch = []
                batch_metadata = {
                    'batch_start_time': datetime.now(),
                    'pipeline_id': self.pipeline_id
                }
        
        # Yield final partial batch
        if batch:
            batch_with_metadata = {
                'batch_id': f"{self.pipeline_id}_{int(time.time() * 1000)}_final",
                'metadata': batch_metadata,
                'records': batch,
                'record_count': len(batch)
            }
            yield batch_with_metadata
    
    def execute_pipeline(self):
        """Execute the complete data processing pipeline"""
        self.metrics.status = ProcessingStatus.RUNNING
        self.metrics.start_time = datetime.now()
        
        self.logger.info(f"Starting pipeline execution: {self.pipeline_id}")
        
        try:
            # Build processing pipeline
            data_stream = self.data_ingestion_generator()
            processed_stream = self.data_processing_generator(data_stream)
            validated_stream = self.data_validation_generator(processed_stream)
            output_batches = self.data_output_generator(
                validated_stream, 
                self.config.get('batch_size', 50)
            )
            
            # Process batches
            batch_count = 0
            for batch in output_batches:
                batch_count += 1
                
                # Simulate output processing (database write, API call, etc.)
                self.logger.info(
                    f"Processing batch {batch_count}: {batch['record_count']} records"
                )
                time.sleep(0.1)  # Simulate I/O operation
                
                # Update metrics
                self.metrics.processing_rate = self.metrics.calculate_rate()
                
                if batch_count % 10 == 0:  # Log progress every 10 batches
                    self.logger.info(
                        f"Pipeline {self.pipeline_id} progress: "
                        f"Processed {self.metrics.records_processed} records, "
                        f"Failed {self.metrics.records_failed} records, "
                        f"Rate: {self.metrics.processing_rate:.2f} records/sec"
                    )
            
            self.metrics.status = ProcessingStatus.COMPLETED
            self.logger.info(f"Pipeline {self.pipeline_id} completed successfully")
            
        except Exception as e:
            self.metrics.status = ProcessingStatus.FAILED
            self.logger.error(f"Pipeline {self.pipeline_id} failed: {e}")
            raise
        
        finally:
            self.metrics.end_time = datetime.now()
            duration = self.metrics.calculate_duration()
            
            self.logger.info(
                f"Pipeline {self.pipeline_id} final metrics: "
                f"Duration: {duration.total_seconds():.2f}s, "
                f"Processed: {self.metrics.records_processed}, "
                f"Failed: {self.metrics.records_failed}, "
                f"Success rate: {((self.metrics.records_processed / (self.metrics.records_processed + self.metrics.records_failed)) * 100):.2f}%"
            )
    
    def stop_pipeline(self):
        """Stop pipeline execution gracefully"""
        self.logger.info(f"Stopping pipeline {self.pipeline_id}")
        self._stop_event.set()
        self.metrics.status = ProcessingStatus.PAUSED
    
    def get_metrics(self) -> ProcessingMetrics:
        """Get current pipeline metrics"""
        return self.metrics

# Sample processors and validators
def financial_data_processor(record: Dict[str, Any]) -> Dict[str, Any]:
    """Process financial transaction data"""
    if record['source'] == 'api' and 'data' in record:
        data = record['data']
        
        # Add derived fields
        record['derived_fields'] = {
            'amount_usd': data['amount'] if data['currency'] == 'USD' else data['amount'] * 1.1,  # Simplified conversion
            'risk_score': random.uniform(0.1, 0.9),
            'processing_fee': data['amount'] * 0.025,
            'category_priority': 'high' if data['category'] in ['gas', 'restaurant'] else 'normal'
        }
    
    return record

def account_data_processor(record: Dict[str, Any]) -> Dict[str, Any]:
    """Process account data"""
    if record['source'] == 'database' and 'data' in record:
        data = record['data']
        
        # Add account insights
        record['insights'] = {
            'balance_tier': (
                'premium' if data['account_balance'] > 10000 else
                'standard' if data['account_balance'] > 1000 else 'basic'
            ),
            'activity_score': random.uniform(0.0, 1.0),
            'account_age_days': random.randint(1, 3650)
        }
    
    return record

def data_completeness_validator(record: Dict[str, Any]) -> bool:
    """Validate data completeness"""
    required_fields = ['source', 'id', 'timestamp', 'data']
    return all(field in record for field in required_fields)

def data_freshness_validator(record: Dict[str, Any]) -> bool:
    """Validate data freshness (within last hour)"""
    try:
        record_time = datetime.fromisoformat(record['timestamp'].replace('Z', '+00:00'))
        now = datetime.now()
        age = now - record_time.replace(tzinfo=None)
        return age.total_seconds() < 3600  # 1 hour
    except:
        return False

def financial_data_validator(record: Dict[str, Any]) -> bool:
    """Validate financial data rules"""
    if record['source'] == 'api' and 'data' in record:
        data = record['data']
        # Check amount is positive and reasonable
        return 0 < data['amount'] < 100000
    return True

# Example usage and testing
def test_enterprise_framework():
    """Test the complete enterprise data processing framework"""
    
    print("=== Enterprise Data Processing Framework Demo ===\n")
    
    # Configure pipeline
    config = {
        'records_per_source': 200,
        'batch_size': 25,
        'max_processing_time': 300  # 5 minutes
    }
    
    # Create pipeline
    pipeline = EnterpriseDataPipeline("FinancialDataPipeline_001", config)
    
    # Add data sources
    api_source = APIDataSource("/api/transactions", rate_limit=0.01)
    db_source = DatabaseDataSource("postgresql://localhost:5432/findb", batch_size=50)
    
    pipeline.add_data_source(api_source)
    pipeline.add_data_source(db_source)
    
    # Add processors
    pipeline.add_processor(financial_data_processor)
    pipeline.add_processor(account_data_processor)
    
    # Add validators
    pipeline.add_validator(data_completeness_validator)
    pipeline.add_validator(data_freshness_validator)
    pipeline.add_validator(financial_data_validator)
    
    # Execute pipeline
    try:
        start_time = time.time()
        pipeline.execute_pipeline()
        execution_time = time.time() - start_time
        
        # Get final metrics
        metrics = pipeline.get_metrics()
        
        print(f"\n=== Pipeline Execution Summary ===")
        print(f"Pipeline ID: {metrics.pipeline_id}")
        print(f"Status: {metrics.status.value}")
        print(f"Execution time: {execution_time:.2f} seconds")
        print(f"Records processed: {metrics.records_processed}")
        print(f"Records failed: {metrics.records_failed}")
        print(f"Processing rate: {metrics.processing_rate:.2f} records/sec")
        print(f"Success rate: {((metrics.records_processed / (metrics.records_processed + metrics.records_failed)) * 100):.2f}%")
        
    except Exception as e:
        print(f"Pipeline execution failed: {e}")
    
    print("\n=== Performance Reports ===")
    
    # Get performance reports from decorated methods
    for source in pipeline.data_sources:
        if hasattr(source.generate_data, 'get_performance_report'):
            print(source.generate_data.get_performance_report())
    
    if hasattr(pipeline.data_ingestion_generator, 'get_performance_report'):
        print(pipeline.data_ingestion_generator.get_performance_report())

if __name__ == "__main__":
    test_enterprise_framework()
```

### Challenge Evaluation Criteria

#### Functionality (40 points)
- [ ] **Multi-source data ingestion** (10 points): Successfully implement API and database data sources
- [ ] **Processing pipeline** (10 points): Configurable processors and validators work correctly
- [ ] **Fault tolerance** (10 points): Circuit breaker and retry mechanisms function properly
- [ ] **Memory efficiency** (10 points): Generators handle large datasets without memory issues

#### Code Quality (30 points)
- [ ] **Decorator design** (10 points): Well-designed, reusable decorators
- [ ] **Generator implementation** (10 points): Efficient generator functions and expressions
- [ ] **Error handling** (5 points): Comprehensive error handling and logging
- [ ] **Code organization** (5 points): Clean, modular, and well-documented code

#### Performance & Monitoring (20 points)
- [ ] **Performance monitoring** (10 points): Comprehensive metrics collection and alerting
- [ ] **Processing efficiency** (10 points): High throughput and low latency processing

#### Enterprise Features (10 points)
- [ ] **Configurability** (5 points): Configurable pipeline components and parameters
- [ ] **Monitoring & alerting** (5 points): Real-time monitoring and intelligent alerting

**Bonus Points (up to 20 additional points)**:
- Implement async/await patterns for concurrent processing
- Add configuration-driven pipeline assembly
- Create a web-based monitoring dashboard
- Implement pipeline orchestration and scheduling
- Add comprehensive unit and integration tests

---

## 💡 Professional Tips for Generators and Decorators

### 🎯 Generator Best Practices

#### Memory Management
```python
# ✅ Good: Use generators for large datasets
def process_large_file(filename):
    with open(filename, 'r') as file:
        for line in file:
            yield process_line(line)

# ❌ Bad: Loading entire file into memory
def process_large_file_bad(filename):
    with open(filename, 'r') as file:
        return [process_line(line) for line in file]
```

#### Generator Composition
```python
# ✅ Good: Compose generators for complex pipelines
def data_pipeline(data_source):
    filtered = (item for item in data_source if item.is_valid())
    transformed = (transform(item) for item in filtered)
    batched = batch_generator(transformed, batch_size=100)
    return batched

# Advanced: Use itertools for efficient composition
import itertools

def advanced_pipeline(sources):
    # Chain multiple sources
    combined = itertools.chain(*sources)
    
    # Take only first N items efficiently
    limited = itertools.islice(combined, 10000)
    
    # Group by key
    grouped = itertools.groupby(limited, key=lambda x: x.category)
    
    return grouped
```

### 🎯 Decorator Best Practices

#### Preserve Function Metadata
```python
import functools

# ✅ Good: Always use functools.wraps
def my_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

# ❌ Bad: Missing functools.wraps loses metadata
def bad_decorator(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper
```

#### Decorator Factories
```python
# ✅ Good: Parameterized decorators for flexibility
def retry(max_attempts=3, delay=1.0, exceptions=(Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    if attempt == max_attempts - 1:
                        raise
                    time.sleep(delay)
        return wrapper
    return decorator

# Usage
@retry(max_attempts=5, delay=2.0, exceptions=(ConnectionError, TimeoutError))
def unreliable_api_call():
    pass
```

### 🎯 Performance Optimization

#### Generator Memory Profiling
```python
from memory_profiler import profile

@profile
def memory_efficient_processing():
    # Use generator expressions instead of list comprehensions
    # for memory-intensive operations
    large_dataset = (expensive_computation(i) for i in range(1000000))
    
    # Process in chunks
    for chunk in chunked(large_dataset, 1000):
        process_chunk(chunk)
```

#### Decorator Performance Monitoring
```python
import time
import functools
from collections import defaultdict

# Global performance registry
PERFORMANCE_STATS = defaultdict(list)

def performance_tracker(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        
        PERFORMANCE_STATS[func.__name__].append(end - start)
        return result
    return wrapper

def get_performance_summary():
    for func_name, times in PERFORMANCE_STATS.items():
        avg_time = sum(times) / len(times)
        print(f"{func_name}: avg {avg_time:.4f}s, calls: {len(times)}")
```

### 🎯 Enterprise Patterns

#### Circuit Breaker Implementation
```python
class CircuitBreaker:
    def __init__(self, failure_threshold=5, recovery_timeout=60):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.failure_count = 0
        self.last_failure_time = None
        self.state = 'CLOSED'  # CLOSED, OPEN, HALF_OPEN
    
    def call(self, func, *args, **kwargs):
        if self.state == 'OPEN':
            if time.time() - self.last_failure_time > self.recovery_timeout:
                self.state = 'HALF_OPEN'
            else:
                raise Exception("Circuit breaker is OPEN")
        
        try:
            result = func(*args, **kwargs)
            self.on_success()
            return result
        except Exception as e:
            self.on_failure()
            raise
    
    def on_success(self):
        self.failure_count = 0
        self.state = 'CLOSED'
    
    def on_failure(self):
        self.failure_count += 1
        self.last_failure_time = time.time()
        
        if self.failure_count >= self.failure_threshold:
            self.state = 'OPEN'
```

#### Data Pipeline Patterns
```python
class DataPipeline:
    def __init__(self):
        self.processors = []
    
    def add_processor(self, processor):
        self.processors.append(processor)
        return self  # Enable method chaining
    
    def process(self, data_source):
        """Process data through all registered processors"""
        current_stream = data_source
        
        for processor in self.processors:
            current_stream = processor(current_stream)
        
        return current_stream
    
    def __call__(self, data_source):
        return self.process(data_source)

# Usage
pipeline = (DataPipeline()
    .add_processor(data_validator)
    .add_processor(data_transformer)
    .add_processor(data_enricher))

result = pipeline(data_source)
```

### 🎯 Testing Strategies

#### Testing Generators
```python
import unittest

class TestGenerators(unittest.TestCase):
    def test_generator_yields_expected_values(self):
        def number_generator(n):
            for i in range(n):
                yield i * 2
        
        gen = number_generator(3)
        self.assertEqual(list(gen), [0, 2, 4])
    
    def test_generator_state_preservation(self):
        def stateful_gen():
            state = {'count': 0}
            while True:
                received = yield state['count']
                if received:
                    state['count'] += received
                else:
                    state['count'] += 1
        
        gen = stateful_gen()
        next(gen)  # Initialize
        self.assertEqual(gen.send(5), 5)
        self.assertEqual(gen.send(3), 8)
```

#### Testing Decorators
```python
class TestDecorators(unittest.TestCase):
    def test_decorator_preserves_function_behavior(self):
        def simple_decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                return func(*args, **kwargs)
            return wrapper
        
        @simple_decorator
        def add(a, b):
            return a + b
        
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add.__name__, 'add')
    
    def test_decorator_side_effects(self):
        calls = []
        
        def logging_decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                calls.append(func.__name__)
                return func(*args, **kwargs)
            return wrapper
        
        @logging_decorator
        def test_function():
            return "called"
        
        test_function()
        self.assertIn('test_function', calls)
```

### 🎯 Debugging and Troubleshooting

#### Generator Debugging
```python
def debug_generator(gen_func):
    """Decorator to debug generator functions"""
    @functools.wraps(gen_func)
    def wrapper(*args, **kwargs):
        gen = gen_func(*args, **kwargs)
        
        def debug_next():
            try:
                value = next(gen)
                print(f"Generator {gen_func.__name__} yielded: {value}")
                return value
            except StopIteration:
                print(f"Generator {gen_func.__name__} exhausted")
                raise
        
        # Replace generator's __next__ method
        gen.__next__ = debug_next
        return gen
    
    return wrapper

@debug_generator
def my_generator(n):
    for i in range(n):
        yield i
```

#### Performance Profiling
```python
import cProfile
import pstats

def profile_function(func):
    """Profile a function's performance"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        profiler = cProfile.Profile()
        profiler.enable()
        
        result = func(*args, **kwargs)
        
        profiler.disable()
        stats = pstats.Stats(profiler)
        stats.sort_stats('cumulative')
        stats.print_stats(10)  # Top 10 functions
        
        return result
    return wrapper
```

### 🎯 Advanced Patterns

#### Async Generators (Python 3.6+)
```python
import asyncio

async def async_data_source():
    for i in range(10):
        await asyncio.sleep(0.1)  # Simulate async I/O
        yield f"data_{i}"

async def process_async_data():
    async for data in async_data_source():
        print(f"Processing: {data}")

# Run with: asyncio.run(process_async_data())
```

#### Context Manager Decorators
```python
from contextlib import contextmanager

@contextmanager
def database_transaction():
    """Context manager for database transactions"""
    conn = get_database_connection()
    trans = conn.begin_transaction()
    try:
        yield conn
        trans.commit()
    except Exception:
        trans.rollback()
        raise
    finally:
        conn.close()

def transactional(func):
    """Decorator to wrap function in database transaction"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        with database_transaction() as conn:
            return func(conn, *args, **kwargs)
    return wrapper

@transactional
def update_user_account(conn, user_id, new_balance):
    # Function automatically runs in transaction
    pass
```

These patterns and tips will help you build production-ready, scalable applications using generators and decorators effectively.

---

## 🔧 Troubleshooting Guide

### Generator Issues

#### Generator Already Exhausted
**Problem**: `StopIteration` exception when trying to iterate generator again
**Solution**: Generators can only be consumed once. Create a new generator instance or convert to list if multiple iterations needed

```python
# ❌ Problem
gen = (x for x in range(5))
list1 = list(gen)  # Works
list2 = list(gen)  # Empty list - generator exhausted

# ✅ Solution 1: Recreate generator
def number_gen():
    return (x for x in range(5))

gen1 = number_gen()
gen2 = number_gen()

# ✅ Solution 2: Use itertools.tee for multiple iterators
import itertools
gen = (x for x in range(5))
gen1, gen2 = itertools.tee(gen, 2)
```

#### Memory Issues with Large Generators
**Problem**: Generator processing too slow or hanging
**Solution**: Implement chunking and progress monitoring

```python
def chunked_generator(generator, chunk_size=1000):
    chunk = []
    for item in generator:
        chunk.append(item)
        if len(chunk) >= chunk_size:
            yield chunk
            chunk = []
    if chunk:
        yield chunk
```

### Decorator Issues

#### Lost Function Metadata
**Problem**: Decorated function loses `__name__`, `__doc__`, etc.
**Solution**: Always use `functools.wraps`

```python
import functools

def my_decorator(func):
    @functools.wraps(func)  # ✅ Preserves metadata
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper
```

#### Decorator Parameter Confusion
**Problem**: Confusion between `@decorator` and `@decorator()`
**Solution**: Understand the difference

```python
# Without parameters - direct decoration
def simple_decorator(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@simple_decorator  # ✅ No parentheses
def my_function():
    pass

# With parameters - decorator factory
def parameterized_decorator(param):
    def decorator(func):
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        return wrapper
    return decorator

@parameterized_decorator("value")  # ✅ With parentheses
def my_function():
    pass
```

### Performance Issues

#### Slow Generator Performance
**Problem**: Generator processing slower than expected
**Solution**: Profile and optimize bottlenecks

```python
import time
import cProfile

def profile_generator(gen_func):
    def wrapper(*args, **kwargs):
        profiler = cProfile.Profile()
        profiler.enable()
        
        gen = gen_func(*args, **kwargs)
        
        profiler.disable()
        profiler.print_stats()
        
        return gen
    return wrapper
```

#### Memory Leaks in Decorators
**Problem**: Decorator holding references to objects
**Solution**: Use weak references when appropriate

```python
import weakref

def caching_decorator(func):
    cache = weakref.WeakValueDictionary()  # ✅ Allows garbage collection
    
    def wrapper(*args, **kwargs):
        key = str(args) + str(kwargs)
        if key in cache:
            return cache[key]
        
        result = func(*args, **kwargs)
        cache[key] = result
        return result
    
    return wrapper
```

---

## 📖 Additional Resources

### Essential Documentation
- **Python Generators**: [PEP 255 - Simple Generators](https://www.python.org/dev/peps/pep-0255/)
- **Generator Expressions**: [PEP 289 - Generator Expressions](https://www.python.org/dev/peps/pep-0289/)
- **Decorators**: [PEP 318 - Decorators for Functions and Methods](https://www.python.org/dev/peps/pep-0318/)
- **Python Documentation**: [Functional Programming HOWTO](https://docs.python.org/3/howto/functional.html)

### Advanced Reading
- **Fluent Python** by Luciano Ramalho - Chapter 14 (Iterables, Iterators, and Generators)
- **Effective Python** by Brett Slatkin - Items covering generators and decorators
- **Python Tricks** by Dan Bader - Advanced decorator patterns

### Online Resources
- **Real Python**: [Python Generators](https://realpython.com/introduction-to-python-generators/)
- **Real Python**: [Python Decorators](https://realpython.com/primer-on-python-decorators/)
- **David Beazley**: [Generator Tricks for Systems Programmers](http://www.dabeaz.com/generators/)

### Tools and Libraries
- **memory_profiler**: Memory usage profiling
- **line_profiler**: Line-by-line performance profiling
- **decorator**: Simplified decorator creation library
- **functools**: Standard library decorator utilities

---

## 🏆 Lab Completion

✅ **Checklist for Lab Completion**:

- [ ] **Environment Setup** (5 points): Advanced Python environment configured with all required packages
- [ ] **Exercise 1** (20 points): Generator functions fundamentals completed with working examples
- [ ] **Exercise 2** (25 points): Basic and advanced decorator patterns implemented successfully
- [ ] **Exercise 3** (20 points): Generator expressions and data pipelines working correctly
- [ ] **Exercise 4** (25 points): Class decorators and meta-programming techniques implemented
- [ ] **Exercise 5** (30 points): Real-world applications combining generators and decorators
- [ ] **Verification Tests** (100 points): All comprehensive tests pass successfully
- [ ] **Advanced Challenge** (200 points): Enterprise data processing framework completed
- [ ] **Code Quality**: Proper error handling, documentation, and best practices followed
- [ ] **Performance Optimization**: Memory-efficient implementations demonstrating generator benefits

**Total Possible Points**: 425 + 20 bonus points

**Grading Scale**:
- **A+ (95-100%)**: 404+ points - Exceptional mastery with innovative solutions
- **A (90-94%)**: 383-403 points - Strong understanding with clean implementations
- **B+ (85-89%)**: 361-382 points - Good grasp with minor improvements needed
- **B (80-84%)**: 340-360 points - Adequate understanding with some gaps
- **C (70-79%)**: 297-339 points - Basic understanding, needs improvement
- **Below C (<70%)**: <297 points - Insufficient understanding, requires review

**Congratulations!** 🎉 You have completed one of the most advanced Python labs. You now have enterprise-level skills in generators and decorators that will serve you throughout your Python development career.

---

## 📞 Support

If you encounter any issues:

### Technical Support
1. **Check the troubleshooting guide** above for common issues
2. **Review performance optimization** tips for efficiency problems
3. **Consult debugging strategies** for complex generator/decorator interactions

### Learning Support
1. **Additional Resources**: Explore the recommended reading materials
2. **Practice Projects**: Build your own generator/decorator libraries
3. **Community Forums**: Join Python communities for advanced discussions
4. **Peer Collaboration**: Work with classmates on complex implementations

### Performance Issues
1. **Memory Profiling**: Use memory_profiler for memory optimization
2. **Performance Testing**: Benchmark your implementations
3. **Code Review**: Have peers review your advanced implementations

---

*Master the art of Python generators and decorators! 🚀*
