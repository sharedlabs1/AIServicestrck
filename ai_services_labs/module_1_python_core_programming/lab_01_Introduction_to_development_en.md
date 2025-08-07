# Lab 01: Introduction to Development Environment Setup

## 📋 Lab Information

- **Module**: Python Core Programming
- **Lab Number**: 1
- **Difficulty Level**: Beginner
- **Estimated Time**: 1-2 hours
- **Created**: 2025-08-06

---

## 🎯 Learning Objectives

By the end of this lab, you will be able to:

1. **Install and configure** VS Code for Python development with essential extensions
2. **Set up Python environment** using Anaconda/Miniconda for package management
3. **Create and manage** Jupyter Notebooks for interactive Python development
4. **Configure** a complete Python development workflow
5. **Understand** the benefits of using integrated development environments

---

## 📚 Prerequisites

- Basic computer literacy and file management skills
- Administrative privileges on your computer for software installation
- Stable internet connection for downloading tools
- Basic understanding of command line operations

---

## 🔧 Environment Setup

### System Requirements
- **Python Version**: 3.8+ (we'll install this via Anaconda)
- **Memory**: 8GB RAM recommended (4GB minimum)
- **Disk Space**: 5GB free space for all tools
- **OS**: Windows 10+, macOS 10.15+, Ubuntu 18.04+

### Installation Steps

#### Step 1: Install Anaconda (Recommended) or Miniconda

**Anaconda** (Full distribution with 250+ packages):
- Download from: https://www.anaconda.com/products/distribution
- Size: ~500MB download, ~3GB installed

**Miniconda** (Minimal installer):
- Download from: https://docs.conda.io/en/latest/miniconda.html
- Size: ~50MB download, ~400MB installed

```bash
# Verify Anaconda/Miniconda installation
conda --version
python --version

# Update conda to latest version
conda update conda

# Create a new environment for AI services
conda create -n ai_services python=3.11
conda activate ai_services
```

#### Step 2: Install VS Code

1. Download VS Code from: https://code.visualstudio.com/
2. Install with default settings
3. Launch VS Code

#### Step 3: Install Essential VS Code Extensions

```bash
# Install extensions via command line (optional)
code --install-extension ms-python.python
code --install-extension ms-python.pylint
code --install-extension ms-toolsai.jupyter
code --install-extension ms-python.black-formatter
code --install-extension ms-python.isort
```

**Or install via VS Code Extensions panel:**
- Python (by Microsoft)
- Jupyter (by Microsoft)  
- Python Docstring Generator
- autoDocstring
- GitLens
- Black Formatter
- isort

#### Step 4: Install Essential Python Packages

```bash
# Activate your environment
conda activate ai_services

# Install essential packages
conda install numpy pandas matplotlib seaborn
conda install jupyter jupyterlab notebook
conda install requests beautifulsoup4
conda install sqlite pytest black flake8

# Install additional packages via pip
pip install python-dotenv
pip install rich  # For beautiful terminal output
```

---

## 🚀 Lab Exercises

### Exercise 1: VS Code Setup and Configuration

**Description**: Set up VS Code as your primary Python IDE with optimal configuration

**Time Estimate**: 20-30 minutes

**Steps**:
1. **Install VS Code** and launch it
2. **Install Python extension** from the Extensions marketplace
3. **Configure Python interpreter**:
   - Press `Ctrl+Shift+P` (Windows/Linux) or `Cmd+Shift+P` (Mac)
   - Type "Python: Select Interpreter"
   - Choose your `ai_services` conda environment
4. **Create a workspace folder** for your projects
5. **Test the setup** by creating a simple Python file

### Exercise 2: Conda Environment Management

**Description**: Learn to create and manage Python environments using conda

**Time Estimate**: 15-20 minutes

**Steps**:
1. **List existing environments**: `conda env list`
2. **Create a project-specific environment**: `conda create -n test_env python=3.11`
3. **Activate the environment**: `conda activate test_env`
4. **Install packages**: `conda install pandas numpy`
5. **Export environment**: `conda env export > environment.yml`
6. **Deactivate and remove**: `conda deactivate` then `conda env remove -n test_env`

### Exercise 3: Jupyter Notebook Setup and First Notebook

**Description**: Create your first Jupyter notebook and understand the interface

**Time Estimate**: 20-25 minutes

**Steps**:
1. **Launch Jupyter Lab**: `jupyter lab` or `jupyter notebook`
2. **Create a new notebook** with Python 3 kernel
3. **Explore the interface**: cells, toolbar, menu system
4. **Create different cell types**: Code, Markdown, Raw
5. **Practice cell operations**: Run, Edit, Delete, Insert
6. **Save and export** your notebook

---

## 💻 Code Examples

### Example 1: VS Code Python Configuration Test

Create a file named `test_setup.py`:

```python
"""
VS Code Setup Test Script
This script tests your Python development environment setup.
"""

import sys
import platform
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

def test_python_setup():
    """Test basic Python setup and installed packages."""
    
    print("🐍 Python Development Environment Test")
    print("=" * 50)
    
    # System Information
    print(f"📍 Python Version: {sys.version}")
    print(f"📍 Platform: {platform.system()} {platform.release()}")
    print(f"📍 Architecture: {platform.architecture()[0]}")
    print(f"📍 Python Executable: {sys.executable}")
    
    # Test Package Imports
    packages = {
        'NumPy': np.__version__,
        'Pandas': pd.__version__,
        'Matplotlib': plt.matplotlib.__version__
    }
    
    print("\n📦 Package Versions:")
    for package, version in packages.items():
        print(f"   ✅ {package}: {version}")
    
    # Simple computation test
    print("\n🧮 Computation Test:")
    test_array = np.random.rand(5)
    test_df = pd.DataFrame({
        'numbers': test_array,
        'squares': test_array ** 2
    })
    
    print(f"   ✅ Created array: {test_array}")
    print(f"   ✅ Created DataFrame with {len(test_df)} rows")
    print(f"   ✅ Mean value: {test_df['numbers'].mean():.3f}")
    
    # Environment check
    print(f"\n🌍 Environment: {'Conda' if 'conda' in sys.executable else 'System Python'}")
    print(f"📅 Test completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    return True

if __name__ == "__main__":
    test_python_setup()
    print("\n🎉 Environment setup test completed successfully!")
```

### Example 2: Conda Environment Manager

Create a file named `environment_manager.py`:

```python
"""
Conda Environment Management Helper
Utility functions for managing conda environments.
"""

import subprocess
import json
import sys

class CondaManager:
    """Helper class for conda environment operations."""
    
    @staticmethod
    def list_environments():
        """List all conda environments."""
        try:
            result = subprocess.run(['conda', 'env', 'list'], 
                                  capture_output=True, text=True)
            print("🌍 Available Conda Environments:")
            print(result.stdout)
            return result.stdout
        except FileNotFoundError:
            print("❌ Conda not found. Please install Anaconda/Miniconda.")
            return None
    
    @staticmethod
    def create_environment(env_name, python_version="3.11"):
        """Create a new conda environment."""
        command = ['conda', 'create', '-n', env_name, f'python={python_version}', '-y']
        try:
            result = subprocess.run(command, capture_output=True, text=True)
            if result.returncode == 0:
                print(f"✅ Environment '{env_name}' created successfully!")
            else:
                print(f"❌ Failed to create environment: {result.stderr}")
            return result.returncode == 0
        except Exception as e:
            print(f"❌ Error creating environment: {e}")
            return False
    
    @staticmethod
    def install_packages(env_name, packages):
        """Install packages in a specific environment."""
        if isinstance(packages, str):
            packages = [packages]
        
        command = ['conda', 'install', '-n', env_name] + packages + ['-y']
        try:
            result = subprocess.run(command, capture_output=True, text=True)
            if result.returncode == 0:
                print(f"✅ Packages installed in '{env_name}': {', '.join(packages)}")
            else:
                print(f"❌ Failed to install packages: {result.stderr}")
            return result.returncode == 0
        except Exception as e:
            print(f"❌ Error installing packages: {e}")
            return False

# Usage example
if __name__ == "__main__":
    manager = CondaManager()
    
    # List current environments
    manager.list_environments()
    
    # Example: Create a test environment (uncomment to run)
    # manager.create_environment("test_lab")
    # manager.install_packages("test_lab", ["numpy", "pandas"])
```

### Example 3: Jupyter Notebook Introduction

Create a notebook named `first_notebook.ipynb` with these cells:

**Cell 1 (Markdown):**
```markdown
# My First Jupyter Notebook

Welcome to Jupyter Notebooks! This is a **markdown cell** where you can write:

- Lists
- **Bold text**
- *Italic text*
- `Code snippets`
- [Links](https://jupyter.org)

## Mathematical Expressions
You can also write LaTeX math: $E = mc^2$ or display equations:

$$\sum_{i=1}^{n} i = \frac{n(n+1)}{2}$$
```

**Cell 2 (Code):**
```python
# This is a code cell
import numpy as np
import matplotlib.pyplot as plt

# Create some sample data
x = np.linspace(0, 10, 100)
y = np.sin(x)

# Create a plot
plt.figure(figsize=(10, 6))
plt.plot(x, y, 'b-', linewidth=2, label='sin(x)')
plt.title('My First Plot in Jupyter')
plt.xlabel('x')
plt.ylabel('sin(x)')
plt.grid(True, alpha=0.3)
plt.legend()
plt.show()

print("🎉 Jupyter notebook is working perfectly!")
```

**Cell 3 (Code):**
```python
# Interactive features demonstration
import pandas as pd

# Create a sample dataset
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'Diana'],
    'Age': [25, 30, 35, 28],
    'Score': [95, 87, 92, 88]
}

df = pd.DataFrame(data)
print("📊 Sample Dataset:")
print(df)

# Calculate some statistics
print(f"\n📈 Average Age: {df['Age'].mean():.1f}")
print(f"📈 Average Score: {df['Score'].mean():.1f}")
print(f"📈 Highest Score: {df['Score'].max()}")
```

---

## ✅ Verification Tests

Run the following tests to verify your implementation:

### Test 1: Environment Setup Verification

**Type**: Integration Test | **Points**: 15

```python
"""
Test script to verify development environment setup
Run this script to ensure all components are properly installed
"""

import subprocess
import sys
import importlib.util

def test_python_installation():
    """Test if Python is properly installed."""
    version = sys.version_info
    print(f"🐍 Python Version: {version.major}.{version.minor}.{version.micro}")
    
    if version >= (3, 8):
        print("✅ Python version check passed")
        return True
    else:
        print("❌ Python version too old. Need 3.8+")
        return False

def test_conda_installation():
    """Test if conda is installed and accessible."""
    try:
        result = subprocess.run(['conda', '--version'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Conda installed: {result.stdout.strip()}")
            return True
    except FileNotFoundError:
        print("❌ Conda not found")
        return False

def test_vscode_installation():
    """Test if VS Code is installed."""
    try:
        result = subprocess.run(['code', '--version'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ VS Code is installed")
            return True
    except FileNotFoundError:
        print("❌ VS Code not found or not in PATH")
        return False

def test_package_imports():
    """Test if essential packages can be imported."""
    packages = ['numpy', 'pandas', 'matplotlib', 'jupyter']
    results = []
    
    for package in packages:
        try:
            spec = importlib.util.find_spec(package)
            if spec is not None:
                print(f"✅ {package} is available")
                results.append(True)
            else:
                print(f"❌ {package} not found")
                results.append(False)
        except ImportError:
            print(f"❌ {package} import failed")
            results.append(False)
    
    return all(results)

def run_all_tests():
    """Run all verification tests."""
    print("🔍 Development Environment Verification")
    print("=" * 50)
    
    tests = [
        ("Python Installation", test_python_installation),
        ("Conda Installation", test_conda_installation),
        ("VS Code Installation", test_vscode_installation),
        ("Package Imports", test_package_imports)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n🧪 Testing {test_name}...")
        result = test_func()
        results.append(result)
    
    print("\n" + "=" * 50)
    if all(results):
        print("🎉 All tests passed! Your environment is ready.")
    else:
        print("⚠️  Some tests failed. Please review the setup steps.")
    
    return all(results)

if __name__ == "__main__":
    run_all_tests()
```

### Test 2: Jupyter Functionality Test

**Type**: Integration Test | **Points**: 10

```python
"""
Test Jupyter installation and basic functionality
"""

import subprocess
import json
import sys

def test_jupyter_installation():
    """Test if Jupyter is properly installed."""
    try:
        # Test jupyter command
        result = subprocess.run(['jupyter', '--version'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Jupyter is installed")
            print(f"   Version info: {result.stdout.strip()}")
            return True
    except FileNotFoundError:
        print("❌ Jupyter not found")
        return False

def test_jupyter_kernels():
    """Test available Jupyter kernels."""
    try:
        result = subprocess.run(['jupyter', 'kernelspec', 'list', '--json'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            kernels = json.loads(result.stdout)
            print("✅ Available Jupyter kernels:")
            for kernel_name in kernels['kernelspecs']:
                print(f"   - {kernel_name}")
            return True
    except Exception as e:
        print(f"❌ Failed to list kernels: {e}")
        return False

if __name__ == "__main__":
    print("🔍 Jupyter Functionality Test")
    print("=" * 40)
    
    test1 = test_jupyter_installation()
    test2 = test_jupyter_kernels()
    
    if test1 and test2:
        print("\n🎉 Jupyter is working correctly!")
    else:
        print("\n⚠️  Jupyter setup needs attention.")
```

---

## 🏆 Challenge

### Challenge: Create Your Development Portfolio Setup

**Objective**: Set up a complete project structure for your AI Services learning journey

**Requirements**:
1. **Create a project directory structure**:
   ```
   ai_services_portfolio/
   ├── week_01_python_basics/
   ├── week_02_data_structures/
   ├── week_03_functions_oop/
   ├── projects/
   │   ├── calculator/
   │   ├── data_analysis/
   │   └── web_scraper/
   ├── notebooks/
   ├── scripts/
   └── docs/
   ```

2. **Create a project template script** that:
   - Automatically creates the directory structure
   - Sets up a virtual environment for each project
   - Creates template files (README.md, requirements.txt, .gitignore)
   - Initializes a git repository

3. **Create a development setup script** that:
   - Checks all required tools are installed
   - Configures VS Code settings for Python
   - Sets up useful code snippets
   - Creates a development checklist

**Bonus Points**:
- Add error handling and logging
- Create a GUI version using tkinter
- Add project templates for different types of Python projects
- Include automated testing setup

---

## 💡 Tips and Best Practices

### 🎯 Development Environment Tips

1. **Virtual Environment Management**:
   - Always use virtual environments for projects
   - Name environments descriptively: `project_name_env`
   - Document environment requirements in `requirements.txt`
   - Use `conda env export > environment.yml` for conda environments

2. **VS Code Productivity Tips**:
   - Learn keyboard shortcuts: `Ctrl+Shift+P` for command palette
   - Use `Ctrl+`` to toggle integrated terminal
   - Install Python extension pack for comprehensive tooling
   - Configure auto-formatting with Black: `"python.formatting.provider": "black"`

3. **Jupyter Notebook Best Practices**:
   - Use descriptive cell headers with markdown
   - Clear output before saving notebooks to version control
   - Break complex logic into multiple cells for easier debugging
   - Use `%timeit` for performance testing
   - Use `%%writefile filename.py` to save code cells as Python files

4. **File Organization**:
   - Create separate folders for scripts, notebooks, data, and documentation
   - Use consistent naming conventions
   - Keep a project README with setup instructions
   - Use .gitignore to exclude temporary files and environments

### 🚀 Advanced Setup Tips

1. **VS Code Extensions for Python Development**:
   - **Python Docstring Generator**: Auto-generate docstrings
   - **Bracket Pair Colorizer**: Visual bracket matching
   - **GitLens**: Enhanced git capabilities
   - **Todo Tree**: Track TODO comments
   - **Python Test Explorer**: Visual test running

2. **Conda Power User Tips**:
   ```bash
   # Create environment from file
   conda env create -f environment.yml
   
   # Update all packages
   conda update --all
   
   # Search for packages
   conda search package_name
   
   # Clean up unused packages
   conda clean --all
   ```

3. **Jupyter Advanced Features**:
   - Use magic commands: `%matplotlib inline`, `%load`, `%run`
   - Install JupyterLab extensions for enhanced functionality
   - Use variable inspector extension for debugging
   - Set up custom CSS for better appearance

4. **Development Workflow**:
   - Start with Jupyter for exploration and prototyping
   - Move stable code to .py files in VS Code
   - Use version control (git) from day one
   - Test code regularly with simple assert statements

### 🔧 Troubleshooting Common Issues

1. **"Python not found" error**:
   - Check if Python is in system PATH
   - Verify virtual environment is activated
   - Use `which python` (Linux/Mac) or `where python` (Windows)

2. **Package import errors**:
   - Ensure you're in the correct virtual environment
   - Check package is installed: `pip list` or `conda list`
   - Try reinstalling: `pip install --upgrade package_name`

3. **Jupyter kernel issues**:
   - Install ipykernel: `pip install ipykernel`
   - Register environment: `python -m ipykernel install --user --name=env_name`
   - Restart Jupyter server

4. **VS Code not detecting Python**:
   - Press `Ctrl+Shift+P` and select "Python: Select Interpreter"
   - Point to your virtual environment's Python executable
   - Reload VS Code window if needed

---

**🎉 Congratulations!** You have successfully set up a complete Python development environment. This foundation will serve you throughout your AI Services learning journey!

---

*Next Lab: [Lab 02 - Basic Syntax and Variables](lab_02_Basic_Syntax_Variables_data_.md)*

---

## 💻 Code Examples

---

## ✅ Verification Tests

Run the following tests to verify your implementation:

### Test 1: Verify Introduction to development environment (VS Code, Anaconda/Miniconda, Jupyter Notebook) Implementation

**Type**: unit_test | **Points**: 10

```python
import unittest

class TestIntroductiontodevelopmentenvironment(VSCode,Anaconda/Miniconda,JupyterNotebook)(unittest.TestCase):
    
    def test_basic_functionality(self):
        """Test basic functionality of Introduction to development environment (VS Code, Anaconda/Miniconda, Jupyter Notebook)"""
        # Add your test implementation here
        self.assertTrue(True, "Basic functionality test")
    
    def test_edge_cases(self):
        """Test edge cases for Introduction to development environment (VS Code, Anaconda/Miniconda, Jupyter Notebook)"""
        # Add edge case tests here
        self.assertTrue(True, "Edge cases test")
    
    def test_error_handling(self):
        """Test error handling for Introduction to development environment (VS Code, Anaconda/Miniconda, Jupyter Notebook)"""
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

**Question**: Which of the following best describes Introduction to development environment (VS Code, Anaconda/Miniconda, Jupyter Notebook)?

- A fundamental concept in Introduction to development environment (VS Code, Anaconda/Miniconda, Jupyter Notebook)
- An advanced technique in Introduction to development environment (VS Code, Anaconda/Miniconda, Jupyter Notebook)
- A tool used for Introduction to development environment (VS Code, Anaconda/Miniconda, Jupyter Notebook)
- A framework for Introduction to development environment (VS Code, Anaconda/Miniconda, Jupyter Notebook)

**Correct Answer**: A
**Explanation**: Explanation about Introduction to development environment (VS Code, Anaconda/Miniconda, Jupyter Notebook) fundamentals

### Question 2 (15 points)

**Type**: practical

**Question**: Implement a simple example demonstrating Introduction to development environment (VS Code, Anaconda/Miniconda, Jupyter Notebook)

**Requirements**:
- Use appropriate syntax for Introduction to development environment (VS Code, Anaconda/Miniconda, Jupyter Notebook)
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
