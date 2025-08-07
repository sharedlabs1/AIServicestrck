# Functions: Defining, calling, arguments, *args, **...

## 📋 Lab Information

- **Module**: Python Core Programming
- **Lab Number**: 5
- **Difficulty Level**: Beginner
- **Estimated Time**: 1-2 hours
- **Created**: 2025-08-06

---

## 🎯 Learning Objectives

1. Apply functions: defining, calling, arguments, *args, **kwargs, scope in real-world scenarios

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
