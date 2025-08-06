"""
Recommendation Engine Component

This component takes the analysis from the previous steps and generates actionable 
recommendations for improving the model's performance on similar tasks in the future.
"""

import logging
from typing import Dict, Any
from langchain_ollama import OllamaLLM

logger = logging.getLogger(__name__)

class RecommendationEngine:
    """Generates actionable recommendations to prevent future failures"""
    
    def __init__(self, llm: OllamaLLM):
        """
        Initialize the recommendation engine
        
        Args:
            llm: The language model instance to use for generating recommendations
        """
        self.llm = llm
        self.system_role = (
            "You are an expert LLM optimization strategist. Your job is to provide "
            "actionable recommendations to developers and prompt engineers to prevent "
            "future failures."
        )
    
    def _build_recommendation_prompt(self, evaluation_data, failure_category: str, root_cause_analysis: str) -> str:
        """
        Build the recommendation generation prompt
        
        Args:
            evaluation_data: The evaluation data object
            failure_category: The classified failure category
            root_cause_analysis: The root cause analysis output
            
        Returns:
            Formatted prompt for recommendation generation
        """
        prompt = f"""Based on the following failure analysis, provide a set of actionable recommendations to mitigate this type of error in the future.

**Failure Analysis Report:**
- **Input:**

{evaluation_data.input_text}

- **Failure Category:** `{failure_category}`
- **Root Cause Explanation:**

{root_cause_analysis}

**Your Task:**
Generate a prioritized list of actionable recommendations. The recommendations should be concrete and targeted at either prompt engineering (for NL inputs), model fine-tuning, or data augmentation.

**Output Format (Markdown):**

### Actionable Recommendations

**1. For Prompt Engineering / Input Refinement:**
   - [Specific suggestions on how to rephrase or add detail to the input to avoid this error. Provide an example of an improved prompt or input structure if possible.]

**2. For Data Augmentation / Fine-Tuning:**
   - [Suggestions for new types of data to add to the training/testing set to teach the model how to handle this case better.]

**3. For Model Configuration (If Applicable):**
   - [Suggestions related to model parameters, such as temperature or top_p, that might influence this type of error.]

Please provide specific, actionable recommendations that directly address the identified root cause."""

        return prompt
    
    def generate_recommendations(self, evaluation_data, failure_category: str, root_cause_analysis: str) -> str:
        """
        Generate actionable recommendations for the given failure
        
        Args:
            evaluation_data: EvaluationData object containing the test case
            failure_category: The classified failure category
            root_cause_analysis: The root cause analysis output
            
        Returns:
            Markdown-formatted recommendations
        """
        logger.info(f"Generating recommendations for InputID: {evaluation_data.input_id}")
        logger.info(f"Failure category: {failure_category}")
        
        try:
            # Build the recommendation prompt
            prompt = self._build_recommendation_prompt(evaluation_data, failure_category, root_cause_analysis)
            
            # Get recommendations from LLM
            response = self.llm.invoke(prompt)
            logger.debug(f"Recommendations response length: {len(response)} characters")
            
            # Clean up the response
            recommendations = self._clean_response(response)
            
            logger.info("Recommendations generated successfully")
            return recommendations
            
        except Exception as e:
            logger.error(f"Error during recommendation generation: {str(e)}")
            return self._generate_fallback_recommendations(evaluation_data, failure_category)
    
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
    
    def _generate_fallback_recommendations(self, evaluation_data, failure_category: str) -> str:
        """
        Generate basic fallback recommendations when LLM fails
        
        Args:
            evaluation_data: The evaluation data object
            failure_category: The classified failure category
            
        Returns:
            Basic fallback recommendations in markdown format
        """
        logger.warning("Generating fallback recommendations")
        
        # Task-specific fallback recommendations
        task_specific_recs = self._get_task_specific_recommendations(evaluation_data.task_type, failure_category)
        
        return f"""### Actionable Recommendations

**1. For Prompt Engineering / Input Refinement:**
{task_specific_recs['prompt_engineering']}

**2. For Data Augmentation / Fine-Tuning:**
{task_specific_recs['data_augmentation']}

**3. For Model Configuration (If Applicable):**
{task_specific_recs['model_configuration']}

*Note: These are general recommendations. For specific insights, please retry the recommendation generation or consult with domain experts.*"""
    
    def _get_task_specific_recommendations(self, task_type: str, failure_category: str) -> Dict[str, str]:
        """
        Get task-specific fallback recommendations
        
        Args:
            task_type: The task type (NL2NL, NL2CODE, or CODE2NL)
            failure_category: The failure category
            
        Returns:
            Dictionary with recommendation categories
        """
        recommendations = {
            "NL2NL": {
                "prompt_engineering": """   - Add explicit instructions about maintaining factual accuracy
   - Include examples of desired output format and style
   - Specify key information that must be preserved
   - Use clear, unambiguous language in prompts""",
                "data_augmentation": """   - Include more examples with similar content complexity
   - Add training data with explicit fact-checking requirements
   - Diversify source material types and domains
   - Include edge cases and challenging scenarios""",
                "model_configuration": """   - Consider lowering temperature for more consistent outputs
   - Adjust max_tokens to ensure complete responses
   - Use appropriate top_p values for controlled creativity"""
            },
            "NL2CODE": {
                "prompt_engineering": """   - Provide clear specifications and constraints
   - Include input/output examples
   - Specify programming language and version
   - Add requirements for error handling and edge cases""",
                "data_augmentation": """   - Include more code examples with similar complexity
   - Add test cases and validation scenarios
   - Include examples of common programming patterns
   - Add security-focused coding examples""",
                "model_configuration": """   - Use lower temperature for more deterministic code generation
   - Adjust context window for longer code examples
   - Consider specialized code generation models"""
            },
            "CODE2NL": {
                "prompt_engineering": """   - Request specific levels of technical detail
   - Ask for explanation of parameters and return values
   - Include requirements for covering edge cases
   - Specify target audience for the explanation""",
                "data_augmentation": """   - Include more code documentation examples
   - Add examples covering various complexity levels
   - Include different documentation styles
   - Add examples explaining edge cases and error handling""",
                "model_configuration": """   - Use moderate temperature for balanced creativity and accuracy
   - Ensure sufficient context for complex code analysis
   - Consider models specialized in code understanding"""
            }
        }
        
        return recommendations.get(task_type, {
            "prompt_engineering": "   - Review and improve prompt clarity and specificity",
            "data_augmentation": "   - Add more relevant training examples",
            "model_configuration": "   - Review model parameters and configuration"
        })
    
    def get_recommendation_template(self) -> str:
        """
        Get the recommendation template structure
        
        Returns:
            Template structure for recommendations
        """
        return """### Actionable Recommendations

**1. For Prompt Engineering / Input Refinement:**
   - [Specific suggestions for improving prompts]

**2. For Data Augmentation / Fine-Tuning:**
   - [Suggestions for training data improvements]

**3. For Model Configuration (If Applicable):**
   - [Suggestions for model parameter adjustments]"""
    
    def validate_recommendations(self, recommendations: str) -> bool:
        """
        Validate that the recommendations contain required sections
        
        Args:
            recommendations: The recommendations text to validate
            
        Returns:
            True if recommendations contain all required sections
        """
        required_sections = [
            "1. For Prompt Engineering / Input Refinement:",
            "2. For Data Augmentation / Fine-Tuning:",
            "3. For Model Configuration (If Applicable):"
        ]
        
        for section in required_sections:
            if section not in recommendations:
                return False
        
        return True
    
    def get_category_specific_recommendations(self, task_type: str, failure_category: str) -> Dict[str, list]:
        """
        Get specific recommendations based on task type and failure category
        
        Args:
            task_type: The task type
            failure_category: The failure category
            
        Returns:
            Dictionary with categorized recommendations
        """
        # This could be expanded with more specific recommendations
        # based on the combination of task type and failure category
        base_recs = self._get_task_specific_recommendations(task_type, failure_category)
        
        return {
            "prompt_engineering": base_recs["prompt_engineering"].split('\n'),
            "data_augmentation": base_recs["data_augmentation"].split('\n'),
            "model_configuration": base_recs["model_configuration"].split('\n')
        } 