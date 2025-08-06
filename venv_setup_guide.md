# Virtual Environment Setup Guide for LLM Explainability System

This guide provides step-by-step instructions for setting up and testing the explainability system using Python virtual environments.

## 🎯 Overview

Using virtual environments ensures:
- **Isolated dependencies**: No conflicts with other Python projects
- **Reproducible environment**: Same setup across different machines
- **Easy cleanup**: Remove entire environment when done
- **Version control**: Specific Python and package versions

## 📋 Prerequisites

Before starting, ensure you have:
- Python 3.8 or higher installed
- Access to a terminal/command prompt
- Ollama server running (for full testing)

## 🚀 Step-by-Step Setup

### Step 1: Check Python Installation

```bash
# Check Python version
python --version
# or
python3 --version

# Should show Python 3.8+ or higher
```

### Step 2: Create Virtual Environment

```bash
# Navigate to the project directory
cd /path/to/explainability

# Create virtual environment
python -m venv explainability_env

# Verify creation
ls -la
# Should show explainability_env directory
```

### Step 3: Activate Virtual Environment

#### On macOS/Linux:
```bash
source explainability_env/bin/activate
```

#### On Windows:
```bash
explainability_env\Scripts\activate
```

#### Verify Activation:
```bash
# Check Python path
which python
# Should show path to your virtual environment

# Check pip path
which pip
# Should also show path to your virtual environment
```

### Step 4: Install Dependencies

```bash
# Upgrade pip to latest version
pip install --upgrade pip

# Install project dependencies
pip install -r requirements.txt

# Verify installation
pip list
```

### Step 5: Test Installation

```bash
# Test basic imports
python -c "import langchain_ollama; print('✅ Dependencies installed successfully!')"

# Run basic tests (no LLM required)
python test_system.py
```

## 🧪 Testing Scenarios

### Scenario 1: Basic Testing (No LLM Required)

Perfect for initial setup verification:

```bash
# Activate virtual environment
source explainability_env/bin/activate

# Run basic tests
python test_system.py

# Expected output:
# 🚀 LLM Evaluation Explainability System Tests
# ==================================================
# 🧪 Running basic tests (no LLM calls)...
# ✅ System initialized successfully
# ✅ Evaluation data created successfully
# ✅ Available NL2CODE categories: 4
# ✅ Available NL2NL categories: 4
# ✅ Available CODE2NL categories: 3
# ✅ Basic tests passed
```

### Scenario 2: Full Testing (LLM Required)

For complete system testing with actual LLM:

```bash
# Activate virtual environment
source explainability_env/bin/activate

# Run full examples
python example_usage.py

# Expected output:
# 🚀 LLM Evaluation Explainability System Demo
# ==================================================
# Initializing system...
# ✅ System initialized successfully!
# 
# 🔍 Running NL2NL Example (Summarization)...
# ============================================================
# ANALYZING: NL2NL_001 (NL2NL)
# ============================================================
# ✅ Analysis completed for NL2NL_001
# 📁 Full report saved as: explainability_report_NL2NL_001.md
```

### Scenario 3: Development Testing

For ongoing development and debugging:

```bash
# Activate virtual environment
source explainability_env/bin/activate

# Enable debug logging
export PYTHONPATH="${PYTHONPATH}:$(pwd)"

# Run with debug output
python -c "
import logging
logging.basicConfig(level=logging.DEBUG)
from explainability_system import ExplainabilitySystem
system = ExplainabilitySystem()
print('✅ System ready for development!')
"
```

## 🔧 Configuration Options

### Custom LLM Configuration

Edit the system initialization in your code:

```python
from explainability_system import ExplainabilitySystem

# Custom configuration
system = ExplainabilitySystem(
    base_url="http://your-ollama-server:11112",  # Your Ollama server
    model="llama3.1:70b",                        # Your preferred model
    timeout=120                                   # Increased timeout
)
```

### Environment Variables

Set environment variables for configuration:

```bash
# Set Ollama server URL
export OLLAMA_BASE_URL="http://your-server:11112"

# Set model name
export OLLAMA_MODEL="llama3.1:70b"

# Set timeout
export OLLAMA_TIMEOUT="120"
```

## 🛠️ Troubleshooting

### Issue 1: Virtual Environment Not Activating

**Symptoms:**
- `which python` shows system Python
- `pip install` installs to system

**Solutions:**
```bash
# Check if virtual environment exists
ls -la explainability_env/

# If it exists, activate it properly
source explainability_env/bin/activate

# If it doesn't exist, recreate it
rm -rf explainability_env
python -m venv explainability_env
source explainability_env/bin/activate
```

### Issue 2: Dependencies Not Installing

**Symptoms:**
- Import errors when running tests
- Missing packages

**Solutions:**
```bash
# Ensure virtual environment is activated
source explainability_env/bin/activate

# Upgrade pip
pip install --upgrade pip

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Check installed packages
pip list | grep langchain
```

### Issue 3: Python Version Issues

**Symptoms:**
- Syntax errors
- Import errors for newer features

**Solutions:**
```bash
# Check Python version in virtual environment
python --version

# If version is too old, recreate with specific Python
rm -rf explainability_env
python3.9 -m venv explainability_env  # Use Python 3.9
source explainability_env/bin/activate
pip install -r requirements.txt
```

### Issue 4: LLM Connection Issues

**Symptoms:**
- Connection timeout errors
- Model not found errors

**Solutions:**
```bash
# Test Ollama connection
curl http://your-ollama-server:11112/api/tags

# Check available models
curl http://your-ollama-server:11112/api/tags | jq '.models[].name'

# Test with simple example
python -c "
from langchain_ollama import OllamaLLM
llm = OllamaLLM(base_url='http://your-server:11112', model='llama3.1:70b')
print('✅ LLM connection successful!')
"
```

## 🧹 Cleanup

### Deactivate Virtual Environment

```bash
# Deactivate when done
deactivate

# Verify deactivation
which python
# Should show system Python
```

### Remove Virtual Environment

```bash
# Remove entire environment
rm -rf explainability_env

# Verify removal
ls -la
# Should not show explainability_env directory
```

## 📊 Testing Checklist

Use this checklist to verify your setup:

- [ ] Python 3.8+ installed
- [ ] Virtual environment created
- [ ] Virtual environment activated
- [ ] Dependencies installed successfully
- [ ] Basic tests pass (no LLM)
- [ ] LLM connection works (if available)
- [ ] Full examples run successfully
- [ ] Reports generated correctly

## 🎯 Quick Commands Reference

```bash
# Setup
python -m venv explainability_env
source explainability_env/bin/activate
pip install -r requirements.txt

# Testing
python test_system.py                    # Basic tests
python example_usage.py                  # Full examples
python -c "import langchain_ollama"     # Quick import test

# Cleanup
deactivate
rm -rf explainability_env
```

## 📚 Additional Resources

- [Python venv documentation](https://docs.python.org/3/library/venv.html)
- [LangChain Ollama integration](https://python.langchain.com/docs/integrations/llms/ollama)
- [Ollama server setup](https://ollama.ai/docs)

---

*This guide ensures reproducible testing environments for the LLM Explainability System.* 