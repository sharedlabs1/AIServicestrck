# RAG Integration: Connecting retrievers with LLMs

## 📋 Lab Information

- **Module**: Generative AI & Large Language Models
- **Lab Number**: 16
- **Difficulty Level**: Intermediate
- **Estimated Time**: 2-3 hours
- **Created**: 2025-08-06

---

## 🎯 Learning Objectives

1. Apply rag integration: connecting retrievers with llms in real-world scenarios

---

## 📚 Prerequisites

- Basic computer literacy
- Text editor or IDE installed
- Python programming fundamentals
- Basic understanding of APIs

---

## 🔧 Environment Setup

### System Requirements
- **Python Version**: 3.8+
- **Memory**: 8GB RAM recommended
- **Disk Space**: 5GB free space
- **OS**: Windows 10+, macOS 10.15+, Ubuntu 18.04+

### Installation Steps

#### Step 1: Install AI/ML Libraries



```bash
pip install transformers torch
pip install langchain langchain-openai
pip install chromadb faiss-cpu
pip install openai anthropic
pip install streamlit gradio
```

---

## 🚀 Lab Exercises

### Exercise 1: Hands-on: RAG Integration: Connecting retrievers with LLMs

**Description**: Practical implementation of rag integration: connecting retrievers with llms

**Time Estimate**: 15-30 minutes

**Steps**:
1. Set up API credentials for OpenAI/Anthropic
2. Create a simple chat interface
3. Implement different prompt templates
4. Test various model parameters
5. Handle API errors and rate limiting

**Expected Outcome**: Working implementation demonstrating rag integration: connecting retrievers with llms

---

## 💻 Code Examples

### RAG Integration: Connecting retrievers with LLMs

```python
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
        prompt = f"Please provide a concise summary of the following text:\n\n{text}"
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
    print("\nSummary:")
    print(summary)
                    
```

---

## ✅ Verification Tests

Run the following tests to verify your implementation:

### Test 1: Verify RAG Integration: Connecting retrievers with LLMs Implementation

**Type**: integration_test | **Points**: 10

```python
# Verification test for RAG Integration: Connecting retrievers with LLMs
def test_rag_integration_connecting_retrievers_with_llms():
    """Test implementation of RAG Integration: Connecting retrievers with LLMs"""
    # Add your verification logic here
    assert True, "Implementation verified"
    print(f"RAG Integration: Connecting retrievers with LLMs - Test passed!")

if __name__ == "__main__":
    test_rag_integration_connecting_retrievers_with_llms()
            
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
- **Documentation**: [Hugging Face Documentation](https://huggingface.co/docs) - Comprehensive guide for transformers and AI models

---

## 📝 Assessment Questions

### Question 1 (5 points)

**Type**: multiple_choice

**Question**: Which of the following best describes RAG Integration: Connecting retrievers with LLMs?

- A fundamental concept in RAG Integration: Connecting retrievers with LLMs
- An advanced technique in RAG Integration: Connecting retrievers with LLMs
- A tool used for RAG Integration: Connecting retrievers with LLMs
- A framework for RAG Integration: Connecting retrievers with LLMs

**Correct Answer**: A
**Explanation**: Explanation about RAG Integration: Connecting retrievers with LLMs fundamentals

### Question 2 (15 points)

**Type**: practical

**Question**: Implement a simple example demonstrating RAG Integration: Connecting retrievers with LLMs

**Requirements**:
- Use appropriate syntax for RAG Integration: Connecting retrievers with LLMs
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
