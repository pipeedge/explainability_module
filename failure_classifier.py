"""
Failure Classifier Component

This component is responsible for categorizing observed failures based on a predefined, 
task-aware taxonomy. It takes evaluation data as input and outputs a structured JSON 
object with the error classification.
"""

import json
import logging
from typing import Dict, Any
from langchain_ollama import OllamaLLM

logger = logging.getLogger(__name__)

class FailureClassifier:
    """Classifies failures based on task-specific taxonomy"""
    
    def __init__(self, llm: OllamaLLM):
        """
        Initialize the failure classifier
        
        Args:
            llm: The language model instance to use for classification
        """
        self.llm = llm
        self.system_role = (
            "You are an expert in software testing and AI quality assurance. "
            "Your task is to analyze the output of a large language model (LLM) "
            "against a reference ground truth and classify the type of error that "
            "has occurred based on the task type."
        )
    
    def _get_failure_taxonomy(self, task_type: str) -> str:
        """
        Get the failure taxonomy for a specific task type
        
        Args:
            task_type: The task type (NL2NL, NL2CODE, or CODE2NL)
            
        Returns:
            String describing the failure taxonomy for the task type
        """
        taxonomies = {
            "NL2NL": """
* **Factual Inconsistency:** The output contains information that contradicts the source text.
* **Hallucination:** The output introduces new, unverifiable, or entirely incorrect information.
* **Loss of Key Information:** The output omits critical details from the source.
* **Stylistic Mismatch:** The output's tone, style, or format is inappropriate for the request.
            """,
            "NL2CODE": """
* **Syntax Error:** The generated code is not syntactically valid and will not compile or run.
* **Logical Error:** The code runs but produces an incorrect result due to flawed logic (e.g., wrong algorithm, off-by-one error).
* **Inefficiency / Non-Idiomatic Code:** The code is correct but is unnecessarily slow, resource-intensive, or does not follow language best practices.
* **Security Vulnerability:** The code introduces a potential security risk (e.g., SQL injection, buffer overflow).
            """,
            "CODE2NL": """
* **Inaccurate Description:** The explanation misrepresents the code's logic, functionality, or purpose.
* **Incomplete Explanation:** The explanation misses important details, such as edge cases, parameters, or return values.
* **Poor Readability:** The explanation is confusing, overly technical, or poorly structured.
            """
        }
        
        return taxonomies.get(task_type, "Unknown task type")
    
    def _build_classification_prompt(self, evaluation_data) -> str:
        """
        Build the classification prompt based on evaluation data
        
        Args:
            evaluation_data: The evaluation data object
            
        Returns:
            Formatted prompt for classification
        """
        taxonomy = self._get_failure_taxonomy(evaluation_data.task_type)
        
        prompt = f"""Given the following evaluation data for an LLM-generated output, please classify the error based on the provided task-specific taxonomy.

**Evaluation Data:**
- **TaskType:** `{evaluation_data.task_type}`
- **InputID:** `{evaluation_data.input_id}`
- **Input (Natural Language or Code):**

{evaluation_data.input_text}

- **Model Output (Failed):**

{evaluation_data.model_output}

- **Reference Output (Ground Truth):**

{evaluation_data.reference_output}

- **Pass/Fail Status:** `Fail`

**Failure Taxonomy:**

{taxonomy}

**Your Task:**
Analyze the "Model Output (Failed)" in relation to the "Reference Output" and the "Input". Respond with a single JSON object containing the primary failure category based on the specified "TaskType".

**Output Format:**
```json
{{
  "failure_category": "YOUR_CLASSIFICATION_HERE"
}}
```

Remember to respond ONLY with the JSON object, no additional text."""

        return prompt
    
    def classify(self, evaluation_data) -> str:
        """
        Classify the failure type for the given evaluation data
        
        Args:
            evaluation_data: EvaluationData object containing the test case
            
        Returns:
            String containing the failure category
        """
        logger.info(f"Classifying failure for InputID: {evaluation_data.input_id}")
        
        try:
            # Build the classification prompt
            prompt = self._build_classification_prompt(evaluation_data)
            
            # Get classification from LLM
            response = self.llm.invoke(prompt)
            logger.debug(f"Raw LLM response: {response}")
            
            # Parse JSON response
            try:
                # Extract JSON from response (in case there's extra text)
                json_start = response.find('{')
                json_end = response.rfind('}') + 1
                if json_start != -1 and json_end != -1:
                    json_str = response[json_start:json_end]
                    result = json.loads(json_str)
                    failure_category = result.get("failure_category", "Unknown")
                else:
                    # Fallback: try to parse the entire response
                    result = json.loads(response)
                    failure_category = result.get("failure_category", "Unknown")
                
                logger.info(f"Classified failure as: {failure_category}")
                return failure_category
                
            except json.JSONDecodeError as e:
                logger.error(f"Failed to parse JSON response: {e}")
                logger.error(f"Response was: {response}")
                # Return a default classification based on task type
                return self._get_default_classification(evaluation_data.task_type)
                
        except Exception as e:
            logger.error(f"Error during classification: {str(e)}")
            return self._get_default_classification(evaluation_data.task_type)
    
    def _get_default_classification(self, task_type: str) -> str:
        """
        Get a default classification when parsing fails
        
        Args:
            task_type: The task type
            
        Returns:
            Default failure category for the task type
        """
        defaults = {
            "NL2NL": "Loss of Key Information",
            "NL2CODE": "Logical Error",
            "CODE2NL": "Incomplete Explanation"
        }
        
        return defaults.get(task_type, "Unknown Error")
    
    def get_available_categories(self, task_type: str) -> list:
        """
        Get list of available failure categories for a task type
        
        Args:
            task_type: The task type (NL2NL, NL2CODE, or CODE2NL)
            
        Returns:
            List of available failure categories
        """
        categories = {
            "NL2NL": [
                "Factual Inconsistency",
                "Hallucination", 
                "Loss of Key Information",
                "Stylistic Mismatch"
            ],
            "NL2CODE": [
                "Syntax Error",
                "Logical Error",
                "Inefficiency / Non-Idiomatic Code",
                "Security Vulnerability"
            ],
            "CODE2NL": [
                "Inaccurate Description",
                "Incomplete Explanation",
                "Poor Readability"
            ]
        }
        
        return categories.get(task_type, []) 