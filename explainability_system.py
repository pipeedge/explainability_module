"""
LLM Evaluation Explainability System

This system provides comprehensive failure analysis for LLM evaluations across three task types:
- NL2NL (Natural Language to Natural Language, e.g., summarization)
- NL2CODE (Natural Language to Code, e.g., text-to-Python)
- CODE2NL (Code to Natural Language, e.g., code documentation)

The system consists of three main components:
1. Failure Classifier: Categorizes failures based on task-specific taxonomy
2. Root Cause Analyzer: Provides detailed analysis of why the failure occurred
3. Recommendation Engine: Generates actionable recommendations for improvement
"""

import json
import logging
from typing import Dict, Any, Optional
from dataclasses import dataclass
from langchain_ollama import OllamaLLM
from failure_classifier import FailureClassifier
from root_cause_analyzer import RootCauseAnalyzer
from recommendation_engine import RecommendationEngine
from report_generator import ReportGenerator
from enhanced_analyzer import EnhancedAnalyzer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class EvaluationData:
    """Data structure for evaluation inputs"""
    input_id: str
    task_type: str  # NL2NL, NL2CODE, or CODE2NL
    input_text: str
    model_output: str
    reference_output: str
    status: str = "Fail"

class ExplainabilitySystem:
    """Main system orchestrating the explainability analysis"""
    
    def __init__(self, base_url: str = "http://10.33.205.34:11112", model: str = "llama3.1:70b", timeout: int = 100):
        """
        Initialize the explainability system with LLM configuration
        
        Args:
            base_url: URL of the Ollama server
            model: Model name to use
            timeout: Request timeout in seconds
        """
        self.llm = OllamaLLM(base_url=base_url, model=model, timeout=timeout)
        
        # Initialize components
        self.failure_classifier = FailureClassifier(self.llm)
        self.root_cause_analyzer = RootCauseAnalyzer(self.llm)
        self.recommendation_engine = RecommendationEngine(self.llm)
        self.report_generator = ReportGenerator()
        self.enhanced_analyzer = EnhancedAnalyzer(self.llm)
        
        logger.info(f"Initialized ExplainabilitySystem with model: {model}")
    
    def analyze_failure(self, evaluation_data: EvaluationData) -> Dict[str, Any]:
        """
        Perform complete failure analysis
        
        Args:
            evaluation_data: The evaluation data to analyze
            
        Returns:
            Dictionary containing all analysis results
        """
        logger.info(f"Starting failure analysis for InputID: {evaluation_data.input_id}")
        
        try:
            # Step 1: Classify the failure
            logger.info("Step 1: Classifying failure...")
            failure_category = self.failure_classifier.classify(evaluation_data)
            logger.info(f"Failure classified as: {failure_category}")
            
            # Step 2: Analyze root cause
            logger.info("Step 2: Analyzing root cause...")
            root_cause_analysis = self.root_cause_analyzer.analyze(evaluation_data, failure_category)
            
            # Step 3: Generate recommendations
            logger.info("Step 3: Generating recommendations...")
            recommendations = self.recommendation_engine.generate_recommendations(
                evaluation_data, failure_category, root_cause_analysis
            )
            
            # Compile results
            analysis_results = {
                "input_id": evaluation_data.input_id,
                "task_type": evaluation_data.task_type,
                "failure_category": failure_category,
                "root_cause_analysis": root_cause_analysis,
                "recommendations": recommendations,
                "evaluation_data": evaluation_data
            }
            
            logger.info(f"Analysis completed for InputID: {evaluation_data.input_id}")
            return analysis_results
            
        except Exception as e:
            logger.error(f"Error during analysis: {str(e)}")
            raise
    
    def generate_report(self, analysis_results: Dict[str, Any]) -> str:
        """
        Generate a comprehensive markdown report
        
        Args:
            analysis_results: Results from analyze_failure method
            
        Returns:
            Formatted markdown report
        """
        return self.report_generator.generate_markdown_report(analysis_results)
    
    def analyze_and_report(self, evaluation_data: EvaluationData, save_to_file: bool = True) -> str:
        """
        Perform complete analysis and generate report
        
        Args:
            evaluation_data: The evaluation data to analyze
            save_to_file: Whether to save the report to a file
            
        Returns:
            Formatted markdown report
        """
        # Perform analysis
        analysis_results = self.analyze_failure(evaluation_data)
        
        # Generate report
        report = self.generate_report(analysis_results)
        
        # Save to file if requested
        if save_to_file:
            filename = f"explainability_report_{evaluation_data.input_id}.md"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(report)
            logger.info(f"Report saved to: {filename}")
        
        return report
    
    def analyze_with_enhanced_methods(self, evaluation_data: EvaluationData) -> Dict[str, Any]:
        """
        Perform enhanced analysis using AutoFL, Defects4CodeLLM, and CALL methods
        
        Args:
            evaluation_data: The evaluation data to analyze
            
        Returns:
            Enhanced analysis results with detailed method-specific insights
        """
        logger.info(f"Starting enhanced analysis for InputID: {evaluation_data.input_id}")
        
        # Standard analysis
        standard_results = self.analyze_failure(evaluation_data)
        
        # Enhanced analysis using referenced methods
        enhanced_results = self.enhanced_analyzer.integrated_analysis(
            evaluation_data.input_text,
            evaluation_data.model_output,
            evaluation_data.reference_output,
            evaluation_data.task_type
        )
        
        # Combine results
        combined_results = {
            **standard_results,
            "enhanced_analysis": enhanced_results,
            "method_integration": {
                "autofl_integration": "Fault localization with suspiciousness scoring",
                "defects4codellm_integration": "Systematic defect pattern detection",
                "call_integration": "LLM-based deep code understanding"
            }
        }
        
        logger.info(f"Enhanced analysis completed for InputID: {evaluation_data.input_id}")
        return combined_results

def main():
    """Example usage of the explainability system"""
    # Example evaluation data
    example_data = EvaluationData(
        input_id="test_001",
        task_type="NL2CODE",
        input_text="Write a Python function to calculate the factorial of a number",
        model_output="def factorial(n):\n    return n * factorial(n-1)",
        reference_output="def factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n-1)"
    )
    
    # Initialize system
    system = ExplainabilitySystem()
    
    # Analyze and generate report
    report = system.analyze_and_report(example_data)
    print(report)

if __name__ == "__main__":
    main() 