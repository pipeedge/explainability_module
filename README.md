# LLM Evaluation Explainability System

A comprehensive system for analyzing and explaining failures in Large Language Model (LLM) evaluations. This system provides detailed failure analysis across three primary task types: NL2NL, NL2CODE, and CODE2NL.

## 🎯 Overview

The system consists of three main components that work together to provide comprehensive failure analysis:

1. **Failure Classifier**: Categorizes failures based on task-specific taxonomy
2. **Root Cause Analyzer**: Provides detailed chain-of-thought analysis of why failures occurred
3. **Recommendation Engine**: Generates actionable recommendations for improvement

## 📋 Supported Task Types

### NL2NL (Natural Language to Natural Language)
- **Examples**: Summarization, translation, paraphrasing
- **Failure Categories**:
  - Factual Inconsistency
  - Hallucination
  - Loss of Key Information
  - Stylistic Mismatch

### NL2CODE (Natural Language to Code)
- **Examples**: Text-to-Python, code generation
- **Failure Categories**:
  - Syntax Error
  - Logical Error
  - Inefficiency / Non-Idiomatic Code
  - Security Vulnerability

### CODE2NL (Code to Natural Language)
- **Examples**: Code documentation, code explanation
- **Failure Categories**:
  - Inaccurate Description
  - Incomplete Explanation
  - Poor Readability

## 🚀 Quick Start

### Prerequisites

1. **Ollama Server**: Make sure you have Ollama running with a suitable model
2. **Python 3.8+**: Required for the system
3. **Virtual Environment**: Recommended for isolated testing

### Installation

#### Option 1: Using Virtual Environment (Recommended)

**Quick Setup (Automated):**
```bash
# Run the automated setup script
./setup_venv.sh
```

**Manual Setup:**
1. **Create and activate a virtual environment:**

```bash
# Create virtual environment
python -m venv explainability_env

# Activate virtual environment
source explainability_env/bin/activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Verify installation:**
```bash
python -c "import langchain_ollama; print('Dependencies installed successfully!')"
```

#### Option 2: Direct Installation

1. Install dependencies directly:
```bash
pip install -r requirements.txt
```

### Configuration

1. **Configure your Ollama server settings** in the code (default: `http://10.33.205.34:11112`)

2. **Test the connection:**
```bash
python test_system.py
```

### Basic Usage

```python
from explainability_system import ExplainabilitySystem, EvaluationData

# Initialize the system
system = ExplainabilitySystem()

# Create evaluation data
evaluation_data = EvaluationData(
    input_id="test_001",
    task_type="NL2CODE",
    input_text="Write a Python function to calculate factorial",
    model_output="def factorial(n): return n * factorial(n-1)",
    reference_output="def factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n-1)"
)

# Analyze and generate report
report = system.analyze_and_report(evaluation_data)
print(report)
```

### Testing and Examples

#### Run Basic Tests (No LLM Required)
```bash
# Test system components without LLM calls
python test_system.py
```

#### Run Full Examples (Requires LLM Connection)
```bash
# Run demonstrations for all three task types
python example_usage.py
```

This will run demonstrations for all three task types and generate sample reports.

#### Deactivate Virtual Environment
When you're done testing, deactivate the virtual environment:
```bash
deactivate
```

## 📁 System Architecture

```
explainability_system.py      # Main orchestrator
├── failure_classifier.py    # Failure classification component
├── root_cause_analyzer.py   # Root cause analysis component
├── recommendation_engine.py # Recommendation generation component
└── report_generator.py      # Report formatting component
```

## 📊 Output Formats

### Markdown Report
The system generates comprehensive markdown reports with:
- Executive summary
- Detailed analysis
- Root cause analysis
- Actionable recommendations
- Technical details

### JSON Report
For programmatic use, the system can also generate structured JSON reports.

## 🔧 Configuration

### LLM Configuration
```python
system = ExplainabilitySystem(
    base_url="http://your-ollama-server:11112",
    model="llama3.1:70b",
    timeout=100
)
```

### Logging
The system uses Python's logging module. Configure as needed:
```python
import logging
logging.basicConfig(level=logging.INFO)
```

## 📈 Example Reports

The system generates detailed reports like:

```markdown
# Explainability Report: NL2CODE_001

## 1. Summary
- **Input ID:** `NL2CODE_001`
- **Task Type:** `NL2CODE`
- **Status:** **FAIL**
- **Failure Category:** `Logical Error`

## 2. Detailed Analysis
[Input, Model Output, and Reference Output sections]

## 3. Root Cause Analysis
[Detailed chain-of-thought analysis]

## 4. Actionable Recommendations
[Specific recommendations for improvement]
```

## 🛠️ Extending the System

### Adding New Task Types
1. Update failure taxonomies in `failure_classifier.py`
2. Add task-specific recommendations in `recommendation_engine.py`
3. Update the `EvaluationData` validation if needed

### Custom Failure Categories
Modify the taxonomy dictionaries in each component to add custom failure categories.

### Integration with Other LLMs
The system is designed to work with any LangChain-compatible LLM. Simply replace the `OllamaLLM` with your preferred LLM.

## 📚 References

The system is inspired by current explainability research:
- [AutoFL](https://github.com/coinse/autofl/)
- [Defects4CodeLLM](https://github.com/ma-labo/defects4codellm)
- [CALL](https://github.com/ZhenlanJi/CALL)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

[Add your license information here]

## 🔍 Troubleshooting

### Common Issues

1. **Connection Error**: Ensure Ollama server is running and accessible
2. **Model Not Found**: Verify the model name and availability on your Ollama server
3. **Timeout Error**: Increase the timeout parameter for complex analyses
4. **Virtual Environment Issues**: Make sure you're in the correct virtual environment

### Environment Setup Issues

#### Virtual Environment Not Activating
```bash
# Check if virtual environment is activated
which python
# Should show path to your virtual environment

# If not activated, activate it:
source explainability_env/bin/activate
```

#### Dependencies Not Found
```bash
# Reinstall dependencies in virtual environment
pip install -r requirements.txt --force-reinstall
```

#### Python Version Issues
```bash
# Check Python version
python --version
# Should be 3.8 or higher

# If using different Python version:
python3 -m venv explainability_env
```

### Debug Mode

Enable debug logging to see detailed system operation:
```python
logging.basicConfig(level=logging.DEBUG)
```

### Testing Without LLM

If you don't have access to an LLM server, you can still test the system components:
```bash
# Run basic tests (no LLM required)
python test_system.py

# This will test:
# - System initialization
# - Data structure creation
# - Component validation
# - Report generation (without LLM calls)
```

## 📞 Support

For questions or issues, please [create an issue](link-to-issues) or contact the development team. 