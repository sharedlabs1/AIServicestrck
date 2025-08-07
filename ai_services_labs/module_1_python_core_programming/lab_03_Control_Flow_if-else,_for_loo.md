# Control Flow: if-else, for loops, while loops

## 📋 Lab Information

- **Module**: Python Core Programming
- **Lab Number**: 3
- **Difficulty Level**: Beginner
- **Estimated Time**: 1-2 hours
- **Created**: 2025-08-06

---

## 🎯 Learning Objectives

1. Apply control flow: if-else, for loops, while loops in real-world scenarios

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

If you encounter any issues:
1. Check the troubleshooting guide above
2. Review the additional resources
3. Consult with your instructor or peers
4. Post questions in the course forum

---

*Happy coding! 🚀*
