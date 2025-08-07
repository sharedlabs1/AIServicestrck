# Database Integration: SQLite, SQL, MongoDB, Postgr...

## 📋 Lab Information

- **Module**: Python Core Programming
- **Lab Number**: 14
- **Difficulty Level**: Intermediate
- **Estimated Time**: 2-3 hours
- **Created**: 2025-08-06

---

## 🎯 Learning Objectives

1. Apply database integration: sqlite, sql, mongodb, postgres in real-world scenarios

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

### Exercise 1: Hands-on: Database Integration: SQLite, SQL, MongoDB, Postgres

**Description**: Practical implementation of database integration: sqlite, sql, mongodb, postgres

**Time Estimate**: 15-30 minutes

**Steps**:
1. Research and understand Database Integration: SQLite, SQL, MongoDB, Postgres
2. Set up necessary tools and libraries for Database Integration: SQLite, SQL, MongoDB, Postgres
3. Implement basic functionality related to Database Integration: SQLite, SQL, MongoDB, Postgres
4. Test and validate the implementation
5. Document findings and create examples

**Expected Outcome**: Working implementation demonstrating database integration: sqlite, sql, mongodb, postgres

---

## 💻 Code Examples

---

## ✅ Verification Tests

Run the following tests to verify your implementation:

### Test 1: Verify Database Integration: SQLite, SQL, MongoDB, Postgres Implementation

**Type**: unit_test | **Points**: 10

```python
import unittest

class TestDatabaseIntegrationSQLite,SQL,MongoDB,Postgres(unittest.TestCase):
    
    def test_basic_functionality(self):
        """Test basic functionality of Database Integration: SQLite, SQL, MongoDB, Postgres"""
        # Add your test implementation here
        self.assertTrue(True, "Basic functionality test")
    
    def test_edge_cases(self):
        """Test edge cases for Database Integration: SQLite, SQL, MongoDB, Postgres"""
        # Add edge case tests here
        self.assertTrue(True, "Edge cases test")
    
    def test_error_handling(self):
        """Test error handling for Database Integration: SQLite, SQL, MongoDB, Postgres"""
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

**Question**: Which of the following best describes Database Integration: SQLite, SQL, MongoDB, Postgres?

- A fundamental concept in Database Integration: SQLite, SQL, MongoDB, Postgres
- An advanced technique in Database Integration: SQLite, SQL, MongoDB, Postgres
- A tool used for Database Integration: SQLite, SQL, MongoDB, Postgres
- A framework for Database Integration: SQLite, SQL, MongoDB, Postgres

**Correct Answer**: A
**Explanation**: Explanation about Database Integration: SQLite, SQL, MongoDB, Postgres fundamentals

### Question 2 (15 points)

**Type**: practical

**Question**: Implement a simple example demonstrating Database Integration: SQLite, SQL, MongoDB, Postgres

**Requirements**:
- Use appropriate syntax for Database Integration: SQLite, SQL, MongoDB, Postgres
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
