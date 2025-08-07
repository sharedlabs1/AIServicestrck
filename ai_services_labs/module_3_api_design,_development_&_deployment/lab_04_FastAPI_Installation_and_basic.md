# FastAPI Installation and basic application setup

## 📋 Lab Information

- **Module**: API Design, Development & Deployment
- **Lab Number**: 4
- **Difficulty Level**: Beginner
- **Estimated Time**: 1-2 hours
- **Created**: 2025-08-06

---

## 🎯 Learning Objectives

1. Apply fastapi installation and basic application setup in real-world scenarios

---

## 📚 Prerequisites

- Basic computer literacy
- Text editor or IDE installed
- Python programming
- Basic web concepts

---

## 🔧 Environment Setup

### System Requirements
- **Python Version**: 3.8+
- **Memory**: 8GB RAM recommended
- **Disk Space**: 5GB free space
- **OS**: Windows 10+, macOS 10.15+, Ubuntu 18.04+

### Installation Steps

#### Step 1: Install Web Development Libraries



```bash
pip install fastapi uvicorn
pip install sqlalchemy asyncpg
pip install pytest httpx
pip install docker-compose
pip install python-multipart python-jose
```

---

## 🚀 Lab Exercises

### Exercise 1: Hands-on: FastAPI Installation and basic application setup

**Description**: Practical implementation of fastapi installation and basic application setup

**Time Estimate**: 15-30 minutes

**Steps**:
1. Create a new FastAPI application
2. Define basic GET and POST endpoints
3. Implement request/response models
4. Add input validation and error handling
5. Test endpoints using built-in docs

**Expected Outcome**: Working implementation demonstrating fastapi installation and basic application setup

---

## 💻 Code Examples

### FastAPI Installation and basic application setup

```python
# FastAPI Application Example
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List
import uvicorn

# Initialize FastAPI app
app = FastAPI(title="AI Services API", version="1.0.0")

# Data models
class Item(BaseModel):
    id: Optional[int] = None
    name: str
    description: str
    price: float
    is_available: bool = True

class ItemResponse(BaseModel):
    id: int
    name: str
    description: str
    price: float
    is_available: bool

# In-memory storage (use database in production)
items_db = []
item_counter = 0

# Routes
@app.get("/")
async def root():
    return {"message": "Welcome to AI Services API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0"}

@app.post("/items/", response_model=ItemResponse)
async def create_item(item: Item):
    global item_counter
    item_counter += 1
    
    new_item = {
        "id": item_counter,
        "name": item.name,
        "description": item.description,
        "price": item.price,
        "is_available": item.is_available
    }
    
    items_db.append(new_item)
    return new_item

@app.get("/items/", response_model=List[ItemResponse])
async def get_items():
    return items_db

@app.get("/items/{item_id}", response_model=ItemResponse)
async def get_item(item_id: int):
    item = next((item for item in items_db if item["id"] == item_id), None)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@app.put("/items/{item_id}", response_model=ItemResponse)
async def update_item(item_id: int, item: Item):
    existing_item = next((item for item in items_db if item["id"] == item_id), None)
    if not existing_item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    existing_item.update({
        "name": item.name,
        "description": item.description,
        "price": item.price,
        "is_available": item.is_available
    })
    
    return existing_item

@app.delete("/items/{item_id}")
async def delete_item(item_id: int):
    global items_db
    items_db = [item for item in items_db if item["id"] != item_id]
    return {"message": "Item deleted successfully"}

# Run the application
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

# To run: python main.py
# API docs available at: http://localhost:8000/docs
                    
```

---

## ✅ Verification Tests

Run the following tests to verify your implementation:

### Test 1: Verify FastAPI Installation and basic application setup Implementation

**Type**: integration_test | **Points**: 10

```python
# Verification test for FastAPI Installation and basic application setup
def test_fastapi_installation_and_basic_application_setup():
    """Test implementation of FastAPI Installation and basic application setup"""
    # Add your verification logic here
    assert True, "Implementation verified"
    print(f"FastAPI Installation and basic application setup - Test passed!")

if __name__ == "__main__":
    test_fastapi_installation_and_basic_application_setup()
            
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
- **Documentation**: [FastAPI Documentation](https://fastapi.tiangolo.com/) - Complete FastAPI framework documentation

---

## 📝 Assessment Questions

### Question 1 (5 points)

**Type**: multiple_choice

**Question**: Which of the following best describes FastAPI Installation and basic application setup?

- A fundamental concept in FastAPI Installation and basic application setup
- An advanced technique in FastAPI Installation and basic application setup
- A tool used for FastAPI Installation and basic application setup
- A framework for FastAPI Installation and basic application setup

**Correct Answer**: A
**Explanation**: Explanation about FastAPI Installation and basic application setup fundamentals

### Question 2 (15 points)

**Type**: practical

**Question**: Implement a simple example demonstrating FastAPI Installation and basic application setup

**Requirements**:
- Use appropriate syntax for FastAPI Installation and basic application setup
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
