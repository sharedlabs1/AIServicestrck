# Basic Syntax: Variables, data types (int, float, s...

## 📋 Lab Information

- **Module**: Python Core Programming
- **Lab Number**: 2
- **Difficulty Level**: Beginner
- **Estimated Time**: 1-2 hours
- **Created**: 2025-08-06

---

## 🎯 Learning Objectives

1. Apply basic syntax: variables, data types (int, float, str, bool), operators in real-world scenarios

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

**Question**: Which of the following best describes Basic Syntax: Variables, data types (int, float, str, bool), operators?

- A fundamental concept in Basic Syntax: Variables, data types (int, float, str, bool), operators
- An advanced technique in Basic Syntax: Variables, data types (int, float, str, bool), operators
- A tool used for Basic Syntax: Variables, data types (int, float, str, bool), operators
- A framework for Basic Syntax: Variables, data types (int, float, str, bool), operators

**Correct Answer**: A
**Explanation**: Explanation about Basic Syntax: Variables, data types (int, float, str, bool), operators fundamentals

### Question 2 (15 points)

**Type**: practical

**Question**: Implement a simple example demonstrating Basic Syntax: Variables, data types (int, float, str, bool), operators

**Requirements**:
- Use appropriate syntax for Basic Syntax: Variables, data types (int, float, str, bool), operators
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
