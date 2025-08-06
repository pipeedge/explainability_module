"""
Root Cause Analyzer Component

This component takes the classified failure and the original data to generate a 
human-readable explanation of why the error occurred, leveraging a chain-of-thought process.
"""

import logging
from typing import Dict, Any
from langchain_ollama import OllamaLLM

logger = logging.getLogger(__name__)

class RootCauseAnalyzer:
    """Analyzes root causes of failures using chain-of-thought reasoning"""
    
    def __init__(self, llm: OllamaLLM):
        """
        Initialize the root cause analyzer
        
        Args:
            llm: The language model instance to use for analysis
        """
        self.llm = llm
        self.system_role = (
            "You are a meticulous AI diagnostic engine. Your purpose is to analyze "
            "a failed test case from an LLM evaluation, identify the root cause of "
            "the failure, and explain it clearly and concisely."
        )
    
    def _build_analysis_prompt(self, evaluation_data, failure_category: str) -> str:
        """
        Build the root cause analysis prompt
        
        Args:
            evaluation_data: The evaluation data object
            failure_category: The classified failure category
            
        Returns:
            Formatted prompt for root cause analysis
        """
        prompt = f"""You have been given a failed test case from an LLM evaluation. Your task is to perform a root cause analysis.

**Evaluation Data:**
- **InputID:** `{evaluation_data.input_id}`
- **TaskType:** `{evaluation_data.task_type}`
- **Input (Natural Language or Code):**

{evaluation_data.input_text}

- **Model Output (Failed):**

{evaluation_data.model_output}

- **Reference Output (Correct):**

{evaluation_data.reference_output}

- **Classified Failure Category:** `{failure_category}`

**Your Task:**
Generate a step-by-step root cause analysis. Follow this reasoning process:
1. **Analyze the Input's Intent:** What was the core request or the primary function of the input data? What key constraints or requirements were specified?
2. **Compare Outputs:** Identify the specific, material differences between the "Model Output (Failed)" and the "Reference Output".
3. **Connect to Failure Category:** Explain how these differences align with the given "{failure_category}" for the specified "{evaluation_data.task_type}".
4. **Hypothesize the Root Cause:** Based on your analysis, what is the most likely reason the model failed? Did it misunderstand a key term or concept? Did it misapply a logical step? Was the input ambiguous?

**Output Format (Markdown):**

### Root Cause Analysis Report

**1. Analysis of Input Intent:**
   - [Your detailed analysis of the user's prompt or source code]

**2. Key Discrepancies Observed:**
   - [Bulleted list of specific differences between the failed output and the reference output]

**3. Explanation of Failure:**
   - [Your explanation of how the discrepancies led to the classified failure]

**4. Inferred Root Cause:**
   - [Your final conclusion on the root cause of the error]

Please provide a thorough analysis following this exact format."""

        return prompt
    
    def analyze(self, evaluation_data, failure_category: str) -> str:
        """
        Perform root cause analysis for the given failure
        
        Args:
            evaluation_data: EvaluationData object containing the test case
            failure_category: The classified failure category
            
        Returns:
            Markdown-formatted root cause analysis
        """
        logger.info(f"Analyzing root cause for InputID: {evaluation_data.input_id}")
        logger.info(f"Failure category: {failure_category}")
        
        try:
            # Build the analysis prompt
            prompt = self._build_analysis_prompt(evaluation_data, failure_category)
            
            # Get analysis from LLM
            response = self.llm.invoke(prompt)
            logger.debug(f"Root cause analysis response length: {len(response)} characters")
            
            # Clean up the response
            analysis = self._clean_response(response)
            
            logger.info("Root cause analysis completed")
            return analysis
            
        except Exception as e:
            logger.error(f"Error during root cause analysis: {str(e)}")
            return self._generate_fallback_analysis(evaluation_data, failure_category)
    
    def _clean_response(self, response: str) -> str:
        """
        Clean and format the LLM response
        
        Args:
            response: Raw response from LLM
            
        Returns:
            Cleaned response
        """
        # Remove any potential system messages or extra formatting
        lines = response.strip().split('\n')
        cleaned_lines = []
        
        for line in lines:
            # Skip empty lines at the beginning
            if not cleaned_lines and not line.strip():
                continue
            cleaned_lines.append(line)
        
        return '\n'.join(cleaned_lines)
    
    def _generate_fallback_analysis(self, evaluation_data, failure_category: str) -> str:
        """
        Generate a basic fallback analysis when LLM fails
        
        Args:
            evaluation_data: The evaluation data object
            failure_category: The classified failure category
            
        Returns:
            Basic fallback analysis in markdown format
        """
        logger.warning("Generating fallback root cause analysis")
        
        return f"""### Root Cause Analysis Report

**1. Analysis of Input Intent:**
   - The input requested: {evaluation_data.input_text[:100]}...
   - Task type: {evaluation_data.task_type}

**2. Key Discrepancies Observed:**
   - The model output differs significantly from the reference output
   - Specific differences require detailed comparison

**3. Explanation of Failure:**
   - The failure has been classified as: {failure_category}
   - This indicates issues in the model's understanding or execution

**4. Inferred Root Cause:**
   - Analysis could not be completed due to system limitations
   - Manual review recommended for detailed root cause identification

*Note: This is a fallback analysis. For detailed insights, please retry the analysis or review manually.*"""
    
    def get_analysis_template(self) -> str:
        """
        Get the analysis template structure
        
        Returns:
            Template structure for root cause analysis
        """
        return """### Root Cause Analysis Report

**1. Analysis of Input Intent:**
   - [Analysis of the user's request or code functionality]

**2. Key Discrepancies Observed:**
   - [Specific differences between failed and reference outputs]

**3. Explanation of Failure:**
   - [How discrepancies relate to the failure category]

**4. Inferred Root Cause:**
   - [Conclusion about why the model failed]"""
    
    def validate_analysis(self, analysis: str) -> bool:
        """
        Validate that the analysis contains required sections
        
        Args:
            analysis: The analysis text to validate
            
        Returns:
            True if analysis contains all required sections
        """
        required_sections = [
            "1. Analysis of Input Intent:",
            "2. Key Discrepancies Observed:",
            "3. Explanation of Failure:",
            "4. Inferred Root Cause:"
        ]
        
        for section in required_sections:
            if section not in analysis:
                return False
        
        return True 