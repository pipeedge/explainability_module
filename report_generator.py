"""
Report Generator Component

This component generates the final comprehensive markdown report that combines
all the analysis results into a human-readable format following the specified template.
"""

import logging
from datetime import datetime
from typing import Dict, Any

logger = logging.getLogger(__name__)

class ReportGenerator:
    """Generates comprehensive markdown reports from analysis results"""
    
    def __init__(self):
        """Initialize the report generator"""
        self.report_template = """# Explainability Report: {input_id}

## 1. Summary

- **Input ID:** `{input_id}`
- **Task Type:** `{task_type}`
- **Status:** **FAIL**
- **Failure Category:** `{failure_category}`
- **Analysis Date:** `{analysis_date}`

---

## 2. Detailed Analysis

### Input

```
{input_text}
```

### Model Output (Failed)

```
{model_output}
```

### Reference Output (Correct)

```
{reference_output}
```

---

## 3. Root Cause Analysis

{root_cause_analysis}

---

## 4. Actionable Recommendations

{recommendations}

---

## 5. Technical Details

- **Analysis System:** LLM Evaluation Explainability System
- **Model Used:** {model_info}
- **Analysis Components:**
  - Failure Classifier
  - Root Cause Analyzer  
  - Recommendation Engine

"""
    
    def generate_markdown_report(self, analysis_results: Dict[str, Any]) -> str:
        """
        Generate a comprehensive markdown report from analysis results
        
        Args:
            analysis_results: Dictionary containing all analysis results
            
        Returns:
            Formatted markdown report
        """
        logger.info(f"Generating report for InputID: {analysis_results['input_id']}")
        
        try:
            evaluation_data = analysis_results['evaluation_data']
            
            # Format the report
            report = self.report_template.format(
                input_id=analysis_results['input_id'],
                task_type=analysis_results['task_type'],
                failure_category=analysis_results['failure_category'],
                analysis_date=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                input_text=evaluation_data.input_text,
                model_output=evaluation_data.model_output,
                reference_output=evaluation_data.reference_output,
                root_cause_analysis=analysis_results['root_cause_analysis'],
                recommendations=analysis_results['recommendations'],
                model_info="Ollama LLM (llama3.1:70b)"
            )
            
            logger.info("Report generated successfully")
            return report
            
        except Exception as e:
            logger.error(f"Error generating report: {str(e)}")
            return self._generate_error_report(analysis_results, str(e))
    
    def _generate_error_report(self, analysis_results: Dict[str, Any], error_message: str) -> str:
        """
        Generate an error report when the main report generation fails
        
        Args:
            analysis_results: Available analysis results
            error_message: The error that occurred
            
        Returns:
            Basic error report
        """
        logger.warning("Generating error report")
        
        input_id = analysis_results.get('input_id', 'unknown')
        task_type = analysis_results.get('task_type', 'unknown')
        
        return f"""# Explainability Report: {input_id} (Error)

## 1. Summary

- **Input ID:** `{input_id}`
- **Task Type:** `{task_type}`
- **Status:** **FAIL**
- **Report Status:** **ERROR**
- **Analysis Date:** `{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}`

---

## 2. Error Information

**Error occurred during report generation:**

```
{error_message}
```

**Available Analysis Results:**
{self._format_available_results(analysis_results)}

---

## 3. Next Steps

1. Check system logs for detailed error information
2. Verify LLM connectivity and configuration
3. Retry analysis with the same input data
4. Contact system administrator if error persists

---

*This is an error report. Please retry the analysis for complete results.*
"""
    
    def _format_available_results(self, analysis_results: Dict[str, Any]) -> str:
        """
        Format available analysis results for error reporting
        
        Args:
            analysis_results: Available analysis results
            
        Returns:
            Formatted string of available results
        """
        available = []
        
        if 'failure_category' in analysis_results:
            available.append(f"- Failure Category: {analysis_results['failure_category']}")
        
        if 'root_cause_analysis' in analysis_results:
            available.append("- Root Cause Analysis: Available")
        
        if 'recommendations' in analysis_results:
            available.append("- Recommendations: Available")
        
        if not available:
            return "- No analysis results available"
        
        return '\n'.join(available)
    
    def generate_summary_report(self, analysis_results: Dict[str, Any]) -> str:
        """
        Generate a brief summary report
        
        Args:
            analysis_results: Dictionary containing all analysis results
            
        Returns:
            Brief summary in markdown format
        """
        evaluation_data = analysis_results['evaluation_data']
        
        summary = f"""## Explainability Summary - {analysis_results['input_id']}

**Task:** {analysis_results['task_type']}  
**Status:** FAIL  
**Category:** {analysis_results['failure_category']}

**Input:** {evaluation_data.input_text[:100]}{'...' if len(evaluation_data.input_text) > 100 else ''}

**Key Issue:** {self._extract_key_issue(analysis_results['root_cause_analysis'])}

**Top Recommendation:** {self._extract_top_recommendation(analysis_results['recommendations'])}
"""
        
        return summary
    
    def _extract_key_issue(self, root_cause_analysis: str) -> str:
        """
        Extract the key issue from root cause analysis
        
        Args:
            root_cause_analysis: The root cause analysis text
            
        Returns:
            Brief description of the key issue
        """
        try:
            # Look for the "Inferred Root Cause" section
            lines = root_cause_analysis.split('\n')
            in_root_cause = False
            
            for line in lines:
                if "4. Inferred Root Cause:" in line:
                    in_root_cause = True
                    continue
                
                if in_root_cause and line.strip() and not line.startswith('**'):
                    # Return the first substantial line after the root cause header
                    return line.strip().replace('- ', '').replace('* ', '')[:150] + '...'
            
            return "Root cause analysis available in full report"
            
        except Exception:
            return "Unable to extract key issue"
    
    def _extract_top_recommendation(self, recommendations: str) -> str:
        """
        Extract the top recommendation from recommendations
        
        Args:
            recommendations: The recommendations text
            
        Returns:
            Brief description of the top recommendation
        """
        try:
            # Look for the first specific recommendation
            lines = recommendations.split('\n')
            
            for line in lines:
                if line.strip().startswith('- ') and len(line.strip()) > 10:
                    return line.strip().replace('- ', '')[:150] + '...'
            
            return "Recommendations available in full report"
            
        except Exception:
            return "Unable to extract top recommendation"
    
    def generate_json_report(self, analysis_results: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate a JSON report for programmatic use
        
        Args:
            analysis_results: Dictionary containing all analysis results
            
        Returns:
            Structured JSON report
        """
        evaluation_data = analysis_results['evaluation_data']
        
        json_report = {
            "report_metadata": {
                "input_id": analysis_results['input_id'],
                "task_type": analysis_results['task_type'],
                "status": "FAIL",
                "analysis_date": datetime.now().isoformat(),
                "system_version": "1.0.0"
            },
            "evaluation_data": {
                "input": evaluation_data.input_text,
                "model_output": evaluation_data.model_output,
                "reference_output": evaluation_data.reference_output
            },
            "analysis_results": {
                "failure_category": analysis_results['failure_category'],
                "root_cause_analysis": analysis_results['root_cause_analysis'],
                "recommendations": analysis_results['recommendations']
            }
        }
        
        return json_report
    
    def save_report(self, report: str, filename: str) -> bool:
        """
        Save report to file
        
        Args:
            report: The report content
            filename: The filename to save to
            
        Returns:
            True if saved successfully, False otherwise
        """
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(report)
            logger.info(f"Report saved to: {filename}")
            return True
        except Exception as e:
            logger.error(f"Error saving report to {filename}: {str(e)}")
            return False 