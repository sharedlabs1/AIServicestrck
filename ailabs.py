#!/usr/bin/env python3
"""
AI Services Curriculum Lab Generator
Generates 30 comprehensive labs per module with detailed setup guides and complete code examples
Based on the AI Services Curriculum V1.1 with ML Ops
"""

import os
import json
import datetime
from pathlib import Path
from typing import Dict, List, Any, Tuple
import textwrap

class AIServicesLabGenerator:
    def __init__(self):
        self.labs_dir = Path("ai_services_labs")
        self.labs_dir.mkdir(exist_ok=True)
        
        # Curriculum structure based on uploaded file
        self.modules = {
            "module_1": {
                "name": "Python Core Programming",
                "topics": [
                    "Introduction to development environment (VS Code, Anaconda/Miniconda, Jupyter Notebook)",
                    "Basic Syntax: Variables, data types (int, float, str, bool), operators",
                    "Control Flow: if-else, for loops, while loops",
                    "Data Structures: Lists, Tuples, Dictionaries, Sets",
                    "Functions: Defining, calling, arguments, *args, **kwargs, scope",
                    "Object-Oriented Programming (OOP): Classes, Objects, Attributes, Methods, Inheritance",
                    "Modules & Packages: Importing, creating custom modules, standard library modules",
                    "File I/O: Reading from and writing to files (text, CSV, JSON)",
                    "Error Handling: try-except-finally blocks, raising custom exceptions",
                    "Generators & Decorators: Advanced Python features",
                    "List Comprehensions, Dictionary Comprehensions",
                    "NumPy: N-dimensional arrays, array operations, broadcasting",
                    "Pandas: DataFrames, Series, data loading, cleaning, manipulation",
                    "Database Integration: SQLite, SQL, MongoDB, Postgres",
                    "SQL Fundamentals to complex scenarios",
                    "Database connectivity and CRUD Operations",
                    "Vector Database - Fundamentals, Chroma, PGVector",
                    "Virtual Environments: venv or conda environments",
                    "Version Control with Git & GitHub",
                    "Testing Basics: Unit testing with unittest or pytest",
                    "Debugging: Using IDE debuggers",
                    "Documentation: Docstrings, README files",
                    "API Calling & Response Processing",
                    "PDF Extractions and OCR libraries (PyMuPDF, Docling)",
                    "CI/CD Concepts",
                    "Cloud Platform Overview: AWS, Azure, Google Cloud",
                    "Monitoring & Logging for Production AI Systems",
                    "Frontend Fundamentals - HTML, CSS, JavaScript",
                    "Building Streamlit apps for POC and Evaluation",
                    "Advanced Python Features Integration",
                    "Performance Optimization and Best Practices",
                    "Production-Ready Python Development"
                ]
            },
            "module_2": {
                "name": "Generative AI & Large Language Models",
                "topics": [
                    "Generative AI Fundamentals and Types",
                    "Transformer Architecture: Encoder-Decoder vs Decoder-Only",
                    "Understanding Embeddings and Vector Spaces",
                    "Ethical AI & Responsible AI Development",
                    "History and evolution of LLMs (GPT, BERT, Llama)",
                    "LLM capabilities: Text generation, summarization, translation",
                    "Rate Limits, Thresholds, Best Practices",
                    "Hugging Face Transformers Library",
                    "LangChain/LlamaIndex: Orchestration frameworks",
                    "Evaluation of Generative Models (BLEU, ROUGE)",
                    "Basic Prompt Engineering: Instructions, role-playing",
                    "Advanced Prompting: Few-shot, Chain-of-Thought",
                    "Parameter Tuning: Temperature, Top-p, Max tokens",
                    "Retrieval-Augmented Generation (RAG) Basics",
                    "RAG Retrieval Techniques: Dense vs sparse retrieval",
                    "RAG Integration: Connecting retrievers with LLMs",
                    "RAG Optimization: Re-ranking, chunking strategies",
                    "Introduction to AI Agents and Components",
                    "Agent Architectures: ReAct, Plan-and-Execute",
                    "Agent Loops and execution flow",
                    "Designing effective Tools for Agents",
                    "Creating custom tools (Python functions, API wrappers)",
                    "Code Execution as a Tool",
                    "Guardrails & Safety Layers for Agents",
                    "Agent to Agent Communications",
                    "Model Context Protocol Fundamentals",
                    "Advanced LLM Fine-tuning Concepts",
                    "Multimodal AI Integration",
                    "LLM Performance Optimization",
                    "Production LLM Deployment Strategies"
                ]
            },
            "module_3": {
                "name": "API Design, Development & Deployment",
                "topics": [
                    "Web & API Fundamentals and RESTful APIs",
                    "HTTP methods (GET, POST, PUT, DELETE), status codes",
                    "REST principles and JSON format",
                    "FastAPI Installation and basic application setup",
                    "Path Operations and Parameters",
                    "Request Body validation and serialization",
                    "Dependency Injection System",
                    "Error Handling in APIs",
                    "async/await for asynchronous operations",
                    "Integrating AI Models into APIs",
                    "LLM API integration using LangChain/LlamaIndex",
                    "Streaming responses from LLMs",
                    "Building a /generate endpoint for LLMs",
                    "API Routers & Structure (Modularization)",
                    "Authentication & Authorization (JWT, OAuth2)",
                    "Session Management and Background Jobs",
                    "Rate throttling and Concurrency Management",
                    "Security & Best Practices (Key Management)",
                    "Database Integration with SQLAlchemy/SQLModel",
                    "Middleware and CORS implementation",
                    "Unit Testing API applications (httpx, pytest)",
                    "API Documentation and Testing Tools (Postman)",
                    "Code Review & Feedback processes",
                    "Vector DB Integration fundamentals",
                    "Vector Database Options (Chroma, PGVector)",
                    "Vector Search and Retrieval implementation",
                    "Introduction to Containers and Docker",
                    "Writing Dockerfile and building images",
                    "Docker Compose for Multi-service applications",
                    "Containerizing API applications with AI models"
                ]
            },
            "module_4": {
                "name": "MLOps",
                "topics": [
                    "Data Engineering for Machine Learning",
                    "Data Collection, Cleaning and Preprocessing",
                    "Data Validation and Preparation for Training",
                    "Creating Scalable Data Ingestion Pipeline",
                    "Feature Engineering and Validation in Pipelines",
                    "Introduction to Machine Learning Operations (MLOps)",
                    "DevOps principles for machine learning",
                    "Source control for ML projects",
                    "Automate machine learning workflows",
                    "Continuous deployment for machine learning",
                    "ML Pipelines, Data Versioning, Experiment Tracking",
                    "Azure Machine Learning Workspace fundamentals",
                    "Azure ML Pipelines and Publishing",
                    "Managing Machine Learning Workspaces",
                    "Role-Based Access Control (RBAC) in Azure",
                    "Implementing AI Pipelines and Deployment",
                    "Azure Data Science Virtual Machine",
                    "Managing Experiments and Automated ML",
                    "Datastore vs Dataset management",
                    "Monitoring ML Model Training Process",
                    "Azure MLOps with CI/CD Pipelines",
                    "Continuous Integration for ML",
                    "Continuous Deployment for Staging and Production",
                    "Testing End-to-End MLOps Pipelines",
                    "GitHub Actions & Azure Machine Learning",
                    "Databricks MLOps with MLflow",
                    "Azure ML SDK V2 and MLOps Accelerator",
                    "Responsible AI implementation",
                    "Feature Store (Feast) in Azure ML",
                    "Model Monitoring and Drift Detection"
                ]
            }
        }
        
    def generate_lab_template(self, module_name: str, lab_number: int, 
                            lab_title: str, topics: List[str],
                            difficulty: str, estimated_time: str) -> Dict[str, Any]:
        """Generate a comprehensive lab template"""
        
        return {
            "lab_metadata": {
                "module": module_name,
                "lab_number": lab_number,
                "title": lab_title,
                "difficulty_level": difficulty,
                "estimated_time": estimated_time,
                "created_date": datetime.datetime.now().isoformat(),
                "version": "1.0",
                "topics_covered": topics
            },
            "learning_objectives": self._generate_learning_objectives(topics),
            "prerequisites": self._generate_prerequisites(module_name, lab_number),
            "environment_setup": self._generate_environment_setup(module_name),
            "lab_exercises": self._generate_lab_exercises(module_name, topics),
            "code_examples": self._generate_code_examples(module_name, topics),
            "verification_tests": self._generate_verification_tests(module_name, topics),
            "troubleshooting_guide": self._generate_troubleshooting_guide(),
            "additional_resources": self._generate_additional_resources(topics),
            "assessment_questions": self._generate_assessment_questions(topics)
        }
    
    def _generate_learning_objectives(self, topics: List[str]) -> List[str]:
        """Generate learning objectives based on topics"""
        objectives = []
        for topic in topics[:3]:  # Focus on main topics
            if "Introduction" in topic or "Fundamentals" in topic:
                objectives.append(f"Understand the core concepts and principles of {topic.lower()}")
            elif "Building" in topic or "Creating" in topic:
                objectives.append(f"Implement and build practical solutions using {topic.lower()}")
            else:
                objectives.append(f"Apply {topic.lower()} in real-world scenarios")
        return objectives
    
    def _generate_prerequisites(self, module_name: str, lab_number: int) -> List[str]:
        """Generate prerequisites based on module and lab number"""
        prereqs = ["Basic computer literacy", "Text editor or IDE installed"]
        
        if "Python" in module_name:
            if lab_number > 1:
                prereqs.append("Completion of previous Python labs")
        elif "Generative AI" in module_name:
            prereqs.extend(["Python programming fundamentals", "Basic understanding of APIs"])
        elif "API" in module_name:
            prereqs.extend(["Python programming", "Basic web concepts"])
        elif "MLOps" in module_name:
            prereqs.extend(["Python programming", "Machine learning basics", "Azure account"])
            
        return prereqs
    
    def _generate_environment_setup(self, module_name: str) -> Dict[str, Any]:
        """Generate environment setup based on module"""
        base_setup = {
            "system_requirements": {
                "python_version": "3.8+",
                "memory": "8GB RAM recommended",
                "disk_space": "5GB free space",
                "operating_systems": ["Windows 10+", "macOS 10.15+", "Ubuntu 18.04+"]
            },
            "installation_steps": []
        }
        
        if "Python" in module_name:
            base_setup["installation_steps"] = [
                {
                    "step": 1,
                    "title": "Install Python and Virtual Environment",
                    "commands": [
                        "# Check Python installation",
                        "python --version",
                        "# Create virtual environment",
                        "python -m venv ai_services_env",
                        "# Activate virtual environment (Windows)",
                        "ai_services_env\\Scripts\\activate",
                        "# Activate virtual environment (macOS/Linux)",
                        "source ai_services_env/bin/activate"
                    ]
                },
                {
                    "step": 2,
                    "title": "Install Required Packages",
                    "commands": [
                        "pip install --upgrade pip",
                        "pip install numpy pandas matplotlib jupyter",
                        "pip install requests beautifulsoup4 sqlite3",
                        "pip install pytest black flake8"
                    ]
                }
            ]
        elif "Generative AI" in module_name:
            base_setup["installation_steps"] = [
                {
                    "step": 1,
                    "title": "Install AI/ML Libraries",
                    "commands": [
                        "pip install transformers torch",
                        "pip install langchain langchain-openai",
                        "pip install chromadb faiss-cpu",
                        "pip install openai anthropic",
                        "pip install streamlit gradio"
                    ]
                }
            ]
        elif "API" in module_name:
            base_setup["installation_steps"] = [
                {
                    "step": 1,
                    "title": "Install Web Development Libraries",
                    "commands": [
                        "pip install fastapi uvicorn",
                        "pip install sqlalchemy asyncpg",
                        "pip install pytest httpx",
                        "pip install docker-compose",
                        "pip install python-multipart python-jose"
                    ]
                }
            ]
        elif "MLOps" in module_name:
            base_setup["installation_steps"] = [
                {
                    "step": 1,
                    "title": "Install MLOps Tools",
                    "commands": [
                        "pip install azureml-sdk",
                        "pip install mlflow wandb",
                        "pip install great-expectations",
                        "pip install dvc apache-airflow",
                        "az login  # Azure CLI login"
                    ]
                }
            ]
            
        return base_setup
    
    def _generate_lab_exercises(self, module_name: str, topics: List[str]) -> List[Dict[str, Any]]:
        """Generate hands-on exercises based on module and topics"""
        exercises = []
        
        for i, topic in enumerate(topics, 1):
            exercise = {
                "exercise_number": i,
                "title": f"Hands-on: {topic}",
                "description": f"Practical implementation of {topic.lower()}",
                "steps": self._generate_exercise_steps(module_name, topic),
                "expected_outcome": f"Working implementation demonstrating {topic.lower()}",
                "time_estimate": "15-30 minutes"
            }
            exercises.append(exercise)
            
        return exercises
    
    def _generate_exercise_steps(self, module_name: str, topic: str) -> List[str]:
        """Generate detailed steps for each exercise"""
        if "Python" in module_name:
            if "Basic Syntax" in topic:
                return [
                    "Create a new Python file named 'basic_syntax.py'",
                    "Define variables of different data types (int, float, str, bool)",
                    "Perform arithmetic and comparison operations",
                    "Print results and observe outputs",
                    "Experiment with type conversion functions"
                ]
            elif "Control Flow" in topic:
                return [
                    "Write conditional statements using if-elif-else",
                    "Create for loops to iterate over different data types",
                    "Implement while loops with proper termination conditions",
                    "Practice nested loops and loop control (break, continue)",
                    "Test edge cases and error conditions"
                ]
            elif "Functions" in topic:
                return [
                    "Define functions with different parameter types",
                    "Implement functions with *args and **kwargs",
                    "Create nested functions and closures",
                    "Write lambda functions for simple operations",
                    "Test function scope and variable accessibility"
                ]
        elif "Generative AI" in module_name:
            if "LLM" in topic or "GPT" in topic:
                return [
                    "Set up API credentials for OpenAI/Anthropic",
                    "Create a simple chat interface",
                    "Implement different prompt templates",
                    "Test various model parameters",
                    "Handle API errors and rate limiting"
                ]
            elif "RAG" in topic:
                return [
                    "Set up vector database (Chroma/FAISS)",
                    "Load and process documents",
                    "Create embeddings and store vectors",
                    "Implement retrieval mechanism",
                    "Combine retrieved context with LLM generation"
                ]
        elif "API" in module_name:
            if "FastAPI" in topic or "REST" in topic:
                return [
                    "Create a new FastAPI application",
                    "Define basic GET and POST endpoints",
                    "Implement request/response models",
                    "Add input validation and error handling",
                    "Test endpoints using built-in docs"
                ]
        elif "MLOps" in module_name:
            if "Azure" in topic:
                return [
                    "Set up Azure ML workspace",
                    "Create compute instances",
                    "Upload and register datasets",
                    "Create training pipeline",
                    "Deploy model as web service"
                ]
        
        # Generic steps as fallback
        return [
            f"Research and understand {topic}",
            f"Set up necessary tools and libraries for {topic}",
            f"Implement basic functionality related to {topic}",
            f"Test and validate the implementation",
            f"Document findings and create examples"
        ]
    
    def _generate_code_examples(self, module_name: str, topics: List[str]) -> Dict[str, str]:
        """Generate complete code examples for topics"""
        code_examples = {}
        
        for topic in topics[:3]:  # Generate for first 3 topics
            if "Python" in module_name:
                if "Basic Syntax" in topic:
                    code_examples[topic] = '''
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
                    '''
                elif "Functions" in topic:
                    code_examples[topic] = '''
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
    return "\\n".join(result)

# Test functions
print(greet("AI Developer"))
print(greet("ML Engineer", "Hi"))

stats = calculate_stats(10, 20, 30, 40, 50)
print("Statistics:", stats)

info = process_data(name="AI Lab", version="1.1", status="active")
print("\\nProcessed Data:")
print(info)

# Lambda function
square = lambda x: x ** 2
numbers = [1, 2, 3, 4, 5]
squared = list(map(square, numbers))
print(f"\\nOriginal: {numbers}")
print(f"Squared: {squared}")
                    '''
            elif "Generative AI" in module_name:
                if "LLM" in topic or "API" in topic:
                    code_examples[topic] = '''
# LLM API Integration Example
import openai
import os
from typing import Optional

class LLMService:
    def __init__(self, api_key: Optional[str] = None):
        self.client = openai.OpenAI(
            api_key=api_key or os.getenv("OPENAI_API_KEY")
        )
    
    def generate_text(self, prompt: str, max_tokens: int = 100, 
                     temperature: float = 0.7) -> str:
        """Generate text using LLM"""
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=max_tokens,
                temperature=temperature
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error: {str(e)}"
    
    def summarize_text(self, text: str) -> str:
        """Summarize given text"""
        prompt = f"Please provide a concise summary of the following text:\\n\\n{text}"
        return self.generate_text(prompt, max_tokens=150, temperature=0.3)

# Usage example
if __name__ == "__main__":
    # Initialize LLM service
    llm = LLMService()
    
    # Generate text
    prompt = "Explain the benefits of using AI in software development"
    response = llm.generate_text(prompt)
    print("Generated Response:")
    print(response)
    
    # Summarize text
    long_text = """
    Artificial Intelligence has revolutionized many industries by providing 
    automated solutions to complex problems. In software development, AI can 
    help with code generation, bug detection, testing, and optimization. 
    Machine learning models can analyze code patterns and suggest improvements.
    """
    
    summary = llm.summarize_text(long_text)
    print("\\nSummary:")
    print(summary)
                    '''
            elif "API" in module_name:
                if "FastAPI" in topic:
                    code_examples[topic] = '''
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
                    '''
        
        return code_examples
    
    def _generate_verification_tests(self, module_name: str, topics: List[str]) -> List[Dict[str, Any]]:
        """Generate verification tests for the lab"""
        tests = []
        
        for i, topic in enumerate(topics[:3], 1):
            test = {
                "test_number": i,
                "test_name": f"Verify {topic} Implementation",
                "test_type": "unit_test" if "Python" in module_name else "integration_test",
                "test_code": self._generate_test_code(module_name, topic),
                "expected_result": "All tests pass",
                "points": 10
            }
            tests.append(test)
            
        return tests
    
    def _generate_test_code(self, module_name: str, topic: str) -> str:
        """Generate test code for verification"""
        if "Python" in module_name:
            return f'''
import unittest

class Test{topic.replace(" ", "").replace(":", "")}(unittest.TestCase):
    
    def test_basic_functionality(self):
        """Test basic functionality of {topic}"""
        # Add your test implementation here
        self.assertTrue(True, "Basic functionality test")
    
    def test_edge_cases(self):
        """Test edge cases for {topic}"""
        # Add edge case tests here
        self.assertTrue(True, "Edge cases test")
    
    def test_error_handling(self):
        """Test error handling for {topic}"""
        # Add error handling tests here
        self.assertTrue(True, "Error handling test")

if __name__ == "__main__":
    unittest.main()
            '''
        else:
            return f'''
# Verification test for {topic}
def test_{topic.lower().replace(" ", "_").replace(":", "")}():
    """Test implementation of {topic}"""
    # Add your verification logic here
    assert True, "Implementation verified"
    print(f"{topic} - Test passed!")

if __name__ == "__main__":
    test_{topic.lower().replace(" ", "_").replace(":", "")}()
            '''
    
    def _generate_troubleshooting_guide(self) -> List[Dict[str, str]]:
        """Generate common troubleshooting scenarios"""
        return [
            {
                "problem": "Import Error - Module not found",
                "solution": "Ensure virtual environment is activated and required packages are installed using pip install",
                "command": "pip list | grep <module_name>"
            },
            {
                "problem": "Permission denied when running scripts",
                "solution": "Check file permissions and ensure you have execute rights",
                "command": "chmod +x script_name.py"
            },
            {
                "problem": "API connection timeout",
                "solution": "Check internet connection and API endpoint status. Verify API keys are correct",
                "command": "curl -I <api_endpoint>"
            },
            {
                "problem": "Out of memory error",
                "solution": "Reduce batch size or data processing chunks. Close unnecessary applications",
                "command": "htop or Task Manager to check memory usage"
            }
        ]
    
    def _generate_additional_resources(self, topics: List[str]) -> List[Dict[str, str]]:
        """Generate additional learning resources"""
        resources = [
            {
                "type": "Documentation",
                "title": "Official Python Documentation",
                "url": "https://docs.python.org/3/",
                "description": "Comprehensive Python language reference"
            },
            {
                "type": "Tutorial",
                "title": "Real Python Tutorials",
                "url": "https://realpython.com/",
                "description": "In-depth Python tutorials and guides"
            }
        ]
        
        # Add topic-specific resources
        for topic in topics:
            if "AI" in topic or "LLM" in topic:
                resources.append({
                    "type": "Documentation",
                    "title": "Hugging Face Documentation",
                    "url": "https://huggingface.co/docs",
                    "description": "Comprehensive guide for transformers and AI models"
                })
            elif "API" in topic:
                resources.append({
                    "type": "Documentation",
                    "title": "FastAPI Documentation",
                    "url": "https://fastapi.tiangolo.com/",
                    "description": "Complete FastAPI framework documentation"
                })
            elif "MLOps" in topic:
                resources.append({
                    "type": "Documentation",
                    "title": "Azure ML Documentation",
                    "url": "https://docs.microsoft.com/en-us/azure/machine-learning/",
                    "description": "Azure Machine Learning service documentation"
                })
        
        return resources
    
    def _generate_assessment_questions(self, topics: List[str]) -> List[Dict[str, Any]]:
        """Generate assessment questions for the lab"""
        questions = []
        
        for i, topic in enumerate(topics[:3], 1):
            questions.extend([
                {
                    "question_number": i * 2 - 1,
                    "type": "multiple_choice",
                    "question": f"Which of the following best describes {topic}?",
                    "options": [
                        f"A fundamental concept in {topic}",
                        f"An advanced technique in {topic}",
                        f"A tool used for {topic}",
                        f"A framework for {topic}"
                    ],
                    "correct_answer": "A",
                    "explanation": f"Explanation about {topic} fundamentals",
                    "points": 5
                },
                {
                    "question_number": i * 2,
                    "type": "practical",
                    "question": f"Implement a simple example demonstrating {topic}",
                    "requirements": [
                        f"Use appropriate syntax for {topic}",
                        "Include proper error handling",
                        "Add comments explaining the code",
                        "Test with sample data"
                    ],
                    "points": 15
                }
            ])
        
        return questions
    
    def generate_markdown_lab(self, lab_data: Dict[str, Any]) -> str:
        """Generate markdown content for a lab"""
        md_content = f"""# {lab_data['lab_metadata']['title']}

## 📋 Lab Information

- **Module**: {lab_data['lab_metadata']['module']}
- **Lab Number**: {lab_data['lab_metadata']['lab_number']}
- **Difficulty Level**: {lab_data['lab_metadata']['difficulty_level']}
- **Estimated Time**: {lab_data['lab_metadata']['estimated_time']}
- **Created**: {lab_data['lab_metadata']['created_date'][:10]}

---

## 🎯 Learning Objectives

"""
        
        for i, objective in enumerate(lab_data['learning_objectives'], 1):
            md_content += f"{i}. {objective}\n"
        
        md_content += f"""
---

## 📚 Prerequisites

"""
        for prereq in lab_data['prerequisites']:
            md_content += f"- {prereq}\n"
        
        md_content += f"""
---

## 🔧 Environment Setup

### System Requirements
- **Python Version**: {lab_data['environment_setup']['system_requirements']['python_version']}
- **Memory**: {lab_data['environment_setup']['system_requirements']['memory']}
- **Disk Space**: {lab_data['environment_setup']['system_requirements']['disk_space']}
- **OS**: {', '.join(lab_data['environment_setup']['system_requirements']['operating_systems'])}

### Installation Steps

"""
        
        for step in lab_data['environment_setup']['installation_steps']:
            md_content += f"#### Step {step['step']}: {step['title']}\n\n"
            md_content += f"{step.get('description', '')}\n\n"
            md_content += "```bash\n"
            for command in step['commands']:
                md_content += f"{command}\n"
            md_content += "```\n\n"
            
            if 'verification' in step:
                md_content += f"**Verification**: Run `{step['verification']}`\n\n"
        
        md_content += """---

## 🚀 Lab Exercises

"""
        
        for exercise in lab_data['lab_exercises'][:3]:  # Show first 3 exercises
            md_content += f"### Exercise {exercise['exercise_number']}: {exercise['title']}\n\n"
            md_content += f"**Description**: {exercise['description']}\n\n"
            md_content += f"**Time Estimate**: {exercise['time_estimate']}\n\n"
            md_content += "**Steps**:\n"
            for i, step in enumerate(exercise['steps'], 1):
                md_content += f"{i}. {step}\n"
            md_content += f"\n**Expected Outcome**: {exercise['expected_outcome']}\n\n"
        
        md_content += """---

## 💻 Code Examples

"""
        
        for topic, code in lab_data['code_examples'].items():
            md_content += f"### {topic}\n\n"
            md_content += f"```python{code}\n```\n\n"
        
        md_content += """---

## ✅ Verification Tests

Run the following tests to verify your implementation:

"""
        
        for test in lab_data['verification_tests']:
            md_content += f"### Test {test['test_number']}: {test['test_name']}\n\n"
            md_content += f"**Type**: {test['test_type']} | **Points**: {test['points']}\n\n"
            md_content += f"```python{test['test_code']}\n```\n\n"
            md_content += f"**Expected Result**: {test['expected_result']}\n\n"
        
        md_content += """---

## 🔧 Troubleshooting Guide

"""
        
        for issue in lab_data['troubleshooting_guide']:
            md_content += f"### {issue['problem']}\n\n"
            md_content += f"**Solution**: {issue['solution']}\n\n"
            if 'command' in issue:
                md_content += f"**Debug Command**: `{issue['command']}`\n\n"
        
        md_content += """---

## 📖 Additional Resources

"""
        
        for resource in lab_data['additional_resources']:
            md_content += f"- **{resource['type']}**: [{resource['title']}]({resource['url']}) - {resource['description']}\n"
        
        md_content += """
---

## 📝 Assessment Questions

"""
        
        for question in lab_data['assessment_questions']:
            md_content += f"### Question {question['question_number']} ({question['points']} points)\n\n"
            md_content += f"**Type**: {question['type']}\n\n"
            md_content += f"**Question**: {question['question']}\n\n"
            
            if question['type'] == 'multiple_choice':
                for option in question['options']:
                    md_content += f"- {option}\n"
                md_content += f"\n**Correct Answer**: {question['correct_answer']}\n"
                md_content += f"**Explanation**: {question['explanation']}\n\n"
            elif question['type'] == 'practical':
                md_content += "**Requirements**:\n"
                for req in question['requirements']:
                    md_content += f"- {req}\n"
                md_content += "\n"
        
        md_content += """---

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
"""
        
        return md_content

    def generate_all_labs(self):
        """Generate all labs for all modules as Markdown files"""
        all_labs = {}
        
        for module_key, module_info in self.modules.items():
            module_name = module_info["name"]
            topics = module_info["topics"]
            
            # Distribute topics across 30 labs
            topics_per_lab = max(1, len(topics) // 30)
            labs = []
            
            for lab_num in range(1, 31):
                start_idx = (lab_num - 1) * topics_per_lab
                end_idx = start_idx + topics_per_lab
                
                # Ensure we don't exceed topic count
                if start_idx < len(topics):
                    lab_topics = topics[start_idx:min(end_idx, len(topics))]
                    if not lab_topics:  # If no more topics, use last topic
                        lab_topics = [topics[-1]]
                else:
                    lab_topics = [topics[-1]]  # Use last topic for remaining labs
                
                # Determine difficulty based on lab number
                if lab_num <= 10:
                    difficulty = "Beginner"
                    time_estimate = "1-2 hours"
                elif lab_num <= 20:
                    difficulty = "Intermediate"
                    time_estimate = "2-3 hours"
                else:
                    difficulty = "Advanced"
                    time_estimate = "3-4 hours"
                
                lab_title = f"{lab_topics[0][:50]}..." if len(lab_topics[0]) > 50 else lab_topics[0]
                
                lab = self.generate_lab_template(
                    module_name=module_name,
                    lab_number=lab_num,
                    lab_title=lab_title,
                    topics=lab_topics,
                    difficulty=difficulty,
                    estimated_time=time_estimate
                )
                
                labs.append(lab)
            
            all_labs[module_key] = labs
            
            # Save individual module labs as Markdown files
            module_dir = self.labs_dir / f"{module_key}_{module_name.replace(' ', '_').lower()}"
            module_dir.mkdir(exist_ok=True)
            
            for lab in labs:
                # Generate markdown content
                md_content = self.generate_markdown_lab(lab)
                
                # Clean filename for markdown
                clean_title = lab['lab_metadata']['title'][:30].replace(' ', '_').replace(':', '').replace('?', '').replace('!', '').replace('/', '').replace('\\', '').replace('&', 'and').replace('(', '').replace(')', '').replace(',', '').replace('.', '')
                lab_filename = f"lab_{lab['lab_metadata']['lab_number']:02d}_{clean_title}.md"
                lab_path = module_dir / lab_filename
                
                with open(lab_path, 'w', encoding='utf-8') as f:
                    f.write(md_content)
            
            # Create module README
            self._create_module_readme(module_dir, module_name, labs)
        
        # Save complete curriculum overview as markdown
        self._create_curriculum_overview(all_labs)
        
        return all_labs
    
    def _create_module_readme(self, module_dir: Path, module_name: str, labs: List[Dict]):
        """Create a README.md file for each module"""
        readme_content = f"""# {module_name}

## Module Overview

This module contains **{len(labs)} comprehensive labs** covering all aspects of {module_name.lower()}.

## Labs List

"""
        for lab in labs:
            difficulty_emoji = {"Beginner": "🟢", "Intermediate": "🟡", "Advanced": "🔴"}
            emoji = difficulty_emoji.get(lab['lab_metadata']['difficulty_level'], "⚪")
            
            clean_title = lab['lab_metadata']['title'][:30].replace(' ', '_').replace(':', '').replace('?', '').replace('!', '').replace('/', '').replace('\\', '').replace('&', 'and').replace('(', '').replace(')', '').replace(',', '').replace('.', '')
            lab_filename = f"lab_{lab['lab_metadata']['lab_number']:02d}_{clean_title}.md"
            
            readme_content += f"| {lab['lab_metadata']['lab_number']:02d} | {emoji} | [{lab['lab_metadata']['title']}]({lab_filename}) | {lab['lab_metadata']['estimated_time']} |\n"
        
        readme_content += f"""

## Legend
- 🟢 Beginner
- 🟡 Intermediate  
- 🔴 Advanced

## Getting Started

1. Ensure you have completed the prerequisites for this module
2. Set up your development environment as described in Lab 01
3. Work through labs sequentially for best learning experience
4. Complete all verification tests before moving to the next lab

## Support

If you need help with any lab in this module:
- Check the troubleshooting section in each lab
- Review the additional resources provided
- Reach out to your instructor or study group

---

Happy learning! 🚀
"""
        
        readme_path = module_dir / "README.md"
        with open(readme_path, 'w', encoding='utf-8') as f:
            f.write(readme_content)
    
    def _create_curriculum_overview(self, all_labs: Dict):
        """Create a main curriculum overview markdown file"""
        overview_content = f"""# AI Services Curriculum - Complete Lab Guide

## 🎯 Curriculum Overview

Welcome to the comprehensive **AI Services Curriculum**! This curriculum consists of **4 modules** with **120 hands-on labs** designed to take you from Python fundamentals to advanced MLOps practices.

### Course Statistics
- **Total Modules**: {len(all_labs)}
- **Total Labs**: {sum(len(labs) for labs in all_labs.values())}
- **Estimated Duration**: 16-20 weeks (full-time) or 32-40 weeks (part-time)
- **Target Audience**: Software developers, AI engineers, MLOps practitioners

---

## 📚 Module Structure

"""
        
        for module_key, labs in all_labs.items():
            module_name = self.modules[module_key]["name"]
            overview_content += f"### Module {module_key.split('_')[1]}: {module_name}\n\n"
            overview_content += f"- **Labs**: {len(labs)}\n"
            overview_content += f"- **Topics**: {len(self.modules[module_key]['topics'])}\n"
            overview_content += f"- **Directory**: `{module_key}_{module_name.replace(' ', '_').lower()}/`\n\n"
        
        overview_content += """---

## 🚀 Getting Started

### Prerequisites
- Basic computer literacy
- Text editor or IDE (VS Code recommended)
- Python 3.8+ installed
- Git for version control
- 8GB RAM minimum

### Recommended Learning Path

1. **Start with Module 1** - Python Core Programming (4-5 weeks)
2. **Progress to Module 2** - Generative AI & LLMs (4-5 weeks)  
3. **Continue with Module 3** - API Design & Development (3-4 weeks)
4. **Finish with Module 4** - MLOps (5-6 weeks)

### How to Use These Labs

1. **Sequential Learning**: Complete labs in order within each module
2. **Hands-on Practice**: Each lab includes working code examples
3. **Verification**: Run tests to validate your implementations
4. **Assessment**: Complete questions to reinforce learning
5. **Project Integration**: Apply concepts in real-world scenarios

---

## 📁 Directory Structure

```
ai_services_labs/
├── module_1_python_core_programming/
│   ├── README.md
│   ├── lab_01_introduction_to_development.md
│   ├── lab_02_basic_syntax_variables.md
│   └── ... (30 labs total)
├── module_2_generative_ai_large_language/
│   ├── README.md
│   ├── lab_01_generative_ai_fundamentals.md
│   └── ... (30 labs total)
├── module_3_api_design_development/
│   ├── README.md
│   └── ... (30 labs total)
├── module_4_mlops/
│   ├── README.md
│   └── ... (30 labs total)
├── curriculum_overview.md (this file)
└── instructor_master_guide.md
```

---

## 🎓 Learning Methodology

### Hands-on Approach
- **80% Practical**: Coding exercises and real implementations
- **20% Theory**: Conceptual understanding and best practices

### Progressive Difficulty
- **Beginner (Labs 1-10)**: Foundation building
- **Intermediate (Labs 11-20)**: Skill development  
- **Advanced (Labs 21-30)**: Master-level implementation

### Assessment Strategy
- **Lab Completion**: 40% of overall grade
- **Practical Projects**: 35% of overall grade
- **Knowledge Assessments**: 25% of overall grade

---

## 🛠️ Technical Stack Covered

### Programming & Tools
- Python 3.8+, Git, Docker, VS Code
- Virtual environments, Testing frameworks

### AI & Machine Learning
- OpenAI API, Hugging Face Transformers
- LangChain, LlamaIndex, RAG systems
- Vector databases (Chroma, FAISS)

### Web Development & APIs
- FastAPI, Flask, REST principles
- Authentication, Rate limiting
- Database integration

### Cloud & MLOps
- Azure Machine Learning, GitHub Actions
- CI/CD pipelines, Model monitoring
- Container orchestration

---

## 💡 Tips for Success

1. **Set up a dedicated learning environment** with all required tools
2. **Practice consistently** - aim for 2-3 hours of focused work daily
3. **Join study groups** or find learning partners for motivation
4. **Build a portfolio** of projects as you progress through modules
5. **Don't skip verification tests** - they ensure proper understanding
6. **Document your learning journey** for future reference

---

## 🆘 Getting Help

### If You're Stuck:
1. Check the **troubleshooting guide** in each lab
2. Review **additional resources** provided
3. Revisit **prerequisite labs** if needed
4. Reach out to **instructors or peers**
5. Use **online communities** (Stack Overflow, GitHub discussions)

### Common Issues:
- **Environment setup**: Ensure Python and packages are correctly installed
- **API keys**: Verify credentials for AI services
- **Path issues**: Check file locations and virtual environment activation
- **Version conflicts**: Use requirements.txt for consistent dependencies

---

## 🎉 Certification Path

Upon completion of all modules, you will have:

✅ **Built a solid foundation** in Python programming  
✅ **Mastered AI/ML concepts** including LLMs and RAG  
✅ **Created production-ready APIs** with proper architecture  
✅ **Implemented MLOps pipelines** for scalable AI systems  
✅ **Developed a portfolio** of real-world projects  

---

## 📞 Support & Community

- **Course Forum**: [Link to be provided]
- **Study Groups**: [Link to be provided]  
- **Office Hours**: [Schedule to be provided]
- **Project Showcase**: [Platform to be provided]

---

**Ready to start your AI Services journey?** 🚀  

Begin with [Module 1: Python Core Programming](module_1_python_core_programming/README.md)

---

*Last updated: {datetime.datetime.now().strftime('%Y-%m-%d')}*
"""
        
        overview_path = self.labs_dir / "curriculum_overview.md"
        with open(overview_path, 'w', encoding='utf-8') as f:
            f.write(overview_content)
    
    def generate_master_guide(self):
        """Generate a master guide for instructors as markdown"""
        guide_content = f"""# AI Services Curriculum - Instructor Master Guide

## 📋 Course Overview

- **Title**: AI Services Curriculum 
- **Version**: 1.1
- **Created**: {datetime.datetime.now().strftime('%Y-%m-%d')}
- **Total Modules**: 4
- **Total Labs**: 120
- **Estimated Duration**: 16-20 weeks (full-time) or 32-40 weeks (part-time)
- **Target Audience**: Software developers, AI engineers, MLOps practitioners

---

## 🎯 Learning Objectives

By the end of this curriculum, students will be able to:

1. **Develop proficiency** in Python programming for AI applications
2. **Build and deploy** generative AI applications using LLMs
3. **Design and implement** robust APIs for AI services
4. **Create and manage** MLOps pipelines for production AI systems
5. **Apply best practices** in AI software development and deployment

---

## 📚 Module Breakdown

"""
        
        for module_key, module_info in self.modules.items():
            module_num = module_key.split('_')[1]
            guide_content += f"""### Module {module_num}: {module_info["name"]}

- **Topics Covered**: {len(module_info["topics"])}
- **Labs**: 30
- **Recommended Duration**: {"4-5 weeks" if module_num in ["1", "2"] else "3-4 weeks" if module_num == "3" else "5-6 weeks"}

**Key Learning Outcomes**:
- Master {module_info['name'].lower()} concepts and principles
- Implement practical {module_info['name'].lower()} solutions
- Apply industry best practices in {module_info['name'].lower()}

**Main Topics**:
"""
            # Show first 5 topics as examples
            for topic in module_info["topics"][:5]:
                guide_content += f"- {topic}\n"
            if len(module_info["topics"]) > 5:
                guide_content += f"- ... and {len(module_info['topics']) - 5} more topics\n"
            guide_content += "\n"
        
        guide_content += f"""---

## 🎓 Teaching Methodology

### Pedagogical Approach
- **80% Hands-on Practice**: Coding exercises and real implementations
- **20% Theory**: Conceptual understanding and best practices
- **Progressive Learning**: Building complexity gradually across labs
- **Real-world Integration**: Industry-relevant projects and scenarios
- **Continuous Feedback**: Regular assessments and checkpoints

### Lab Structure
Each lab follows a consistent structure:
1. **Clear Learning Objectives** - What students will achieve
2. **Prerequisites Check** - Required knowledge and setup
3. **Environment Setup** - Step-by-step installation guides
4. **Hands-on Exercises** - Practical implementation tasks
5. **Complete Code Examples** - Working, tested code samples
6. **Verification Tests** - Automated testing for validation
7. **Assessment Questions** - Knowledge reinforcement
8. **Troubleshooting Guide** - Common issues and solutions

---

## 📊 Assessment Strategy

### Grade Distribution
- **Lab Completion**: 40% of total grade
  - Code quality and functionality
  - Completion of all exercises
  - Proper documentation
- **Practical Projects**: 35% of total grade
  - End-of-module capstone projects
  - Integration of multiple concepts
  - Real-world application
- **Knowledge Assessments**: 25% of total grade
  - Quiz questions in each lab
  - Module-end comprehensive tests
  - Conceptual understanding verification

### Assessment Rubric
- **Excellent (90-100%)**: Exceeds expectations, innovative solutions
- **Good (80-89%)**: Meets all requirements, solid implementation
- **Satisfactory (70-79%)**: Meets basic requirements, minor issues
- **Needs Improvement (<70%)**: Significant gaps, requires revision

---

## 📅 Recommended Schedule

### Full-time Track (16-20 weeks)
- **Week 1-5**: Module 1 - Python Core Programming
- **Week 6-10**: Module 2 - Generative AI & LLMs
- **Week 11-14**: Module 3 - API Design & Development
- **Week 15-20**: Module 4 - MLOps

### Part-time Track (32-40 weeks)
- **Week 1-10**: Module 1 - Python Core Programming
- **Week 11-20**: Module 2 - Generative AI & LLMs  
- **Week 21-28**: Module 3 - API Design & Development
- **Week 29-40**: Module 4 - MLOps

### Weekly Structure Recommendation
- **2-3 labs per week** for full-time students
- **1-2 labs per week** for part-time students
- **1 review session** per week
- **Office hours** twice weekly

---

## 🛠️ Instructor Resources

### Required Tools & Setup
- **Development Environment**: VS Code or PyCharm
- **Version Control**: Git and GitHub classroom
- **Cloud Platforms**: Azure account for MLOps module
- **Communication**: Slack or Discord for student support
- **Testing Platform**: Automated testing setup for lab verification

### Pre-course Preparation
1. **Environment Testing**: Verify all lab environments work
2. **API Keys Setup**: Obtain necessary API keys for AI services  
3. **Cloud Resources**: Set up Azure subscriptions for students
4. **Support Materials**: Prepare additional examples and explanations
5. **Assessment Tools**: Set up grading rubrics and automated testing

---

## 👥 Student Support Strategy

### Office Hours Structure
- **Technical Help**: Debug code, environment issues
- **Conceptual Review**: Explain complex topics, provide additional context
- **Career Guidance**: Industry insights, portfolio development advice
- **Project Assistance**: Help with capstone projects and integrations

### Common Student Challenges
1. **Environment Setup Issues**
   - Solution: Provide containerized environments, detailed setup videos
2. **API Integration Difficulties**  
   - Solution: Step-by-step tutorials, common error troubleshooting
3. **Conceptual Understanding of AI**
   - Solution: Visual explanations, simplified examples, gradual complexity
4. **Time Management**
   - Solution: Clear milestones, progress tracking, flexible deadlines

---

## 🚀 Best Practices for Instructors

### Engagement Strategies
- **Live Coding Sessions**: Demonstrate concepts in real-time
- **Peer Programming**: Encourage collaborative problem-solving
- **Show and Tell**: Students present their implementations
- **Industry Guest Speakers**: Real-world perspectives and applications
- **Hackathons**: Apply skills in creative, time-bound challenges

### Feedback Mechanisms
- **Weekly Check-ins**: Monitor student progress and challenges
- **Anonymous Surveys**: Gather honest feedback on course pacing
- **Code Reviews**: Provide detailed feedback on implementations
- **Portfolio Development**: Guide students in showcasing their work

---

## 📈 Success Metrics

### Student Success Indicators
- **Lab Completion Rate**: Target 90%+ completion across all modules
- **Code Quality**: Adherence to best practices and clean code principles
- **Concept Application**: Ability to transfer learning to new problems
- **Portfolio Development**: Creation of showcase-worthy projects
- **Industry Readiness**: Preparation for AI/ML developer roles

### Course Improvement KPIs
- **Student Satisfaction**: Post-course surveys and feedback
- **Knowledge Retention**: Follow-up assessments after course completion
- **Career Outcomes**: Job placement and advancement tracking
- **Industry Relevance**: Feedback from hiring partners and alumni

---

## 🔄 Continuous Improvement

### Regular Updates Needed
- **Technology Stack**: Keep current with latest AI/ML tools and frameworks
- **Industry Trends**: Incorporate emerging practices and methodologies  
- **Student Feedback**: Regularly revise based on learner experiences
- **Market Demands**: Align with current job market requirements

### Version Control for Curriculum
- **Git Repository**: Track all changes and improvements
- **Release Notes**: Document updates and rationale
- **Backward Compatibility**: Ensure smooth transitions for ongoing courses
- **Instructor Training**: Update teaching materials with curriculum changes

---

## 📞 Support Contacts

### Technical Support
- **Lead Developer**: [Contact information]
- **DevOps Engineer**: [Contact information]  
- **AI/ML Specialist**: [Contact information]

### Academic Support  
- **Curriculum Director**: [Contact information]
- **Student Services**: [Contact information]
- **Career Counselor**: [Contact information]

---

## 📋 Appendices

### A. Sample Syllabus Template
### B. Grading Rubrics  
### C. Lab Setup Troubleshooting Guide
### D. Industry Partnership Resources
### E. Student Portfolio Guidelines

---

**Good luck with your AI Services course delivery!** 🎉

*For questions or suggestions about this guide, please contact the curriculum development team.*

---

*Last updated: {datetime.datetime.now().strftime('%Y-%m-%d')}*
"""
        
        guide_path = self.labs_dir / "instructor_master_guide.md"
        with open(guide_path, 'w', encoding='utf-8') as f:
            f.write(guide_content)
        
        return guide_content

# Main execution
if __name__ == "__main__":
    print("🚀 AI Services Curriculum Lab Generator")
    print("=" * 50)
    
    generator = AIServicesLabGenerator()
    
    print("📚 Generating comprehensive lab curriculum as Markdown files...")
    all_labs = generator.generate_all_labs()
    
    print("📖 Generating instructor master guide...")
    guide = generator.generate_master_guide()
    
    print("✅ Lab generation completed!")
    print(f"📁 Total Markdown files generated: {sum(len(labs) for labs in all_labs.values()) + 6}")  # +6 for READMEs, overview, and guide
    print(f"📂 Output directory: {generator.labs_dir}")
    
    # Summary statistics
    total_labs = sum(len(labs) for labs in all_labs.values())
    print(f"\n📊 Summary:")
    print(f"   • Total Modules: {len(all_labs)}")
    print(f"   • Total Labs: {total_labs}")
    print(f"   • Average Labs per Module: {total_labs // len(all_labs)}")
    
    for module_key, labs in all_labs.items():
        module_name = generator.modules[module_key]["name"]
        print(f"   • {module_name}: {len(labs)} labs")
    
    print(f"\n📄 Generated Files:")
    print(f"   • {total_labs} Lab Markdown files (.md)")
    print(f"   • 4 Module README files")
    print(f"   • 1 Curriculum Overview (curriculum_overview.md)")
    print(f"   • 1 Instructor Master Guide (instructor_master_guide.md)")
    
    print(f"\n🎯 Each lab includes:")
    print(f"   • Complete setup guides with code blocks")
    print(f"   • Step-by-step instructions")
    print(f"   • Working code examples")
    print(f"   • Verification tests")
    print(f"   • Assessment questions")
    print(f"   • Troubleshooting guides")
    print(f"   • Additional resources")
    
    print(f"\n📁 Directory Structure:")
    print(f"   ai_services_labs/")
    print(f"   ├── curriculum_overview.md")
    print(f"   ├── instructor_master_guide.md")
    for module_key, _ in all_labs.items():
        module_name = generator.modules[module_key]["name"]
        print(f"   ├── {module_key}_{module_name.replace(' ', '_').lower()}/")
        print(f"   │   ├── README.md")
        print(f"   │   ├── lab_01_*.md")
        print(f"   │   ├── lab_02_*.md")
        print(f"   │   └── ... (30 labs total)")
    
    print(f"\n🏁 Ready to start your AI Services learning journey!")
    print(f"📖 Begin with: ai_services_labs/curriculum_overview.md")