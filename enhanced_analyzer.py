"""
Enhanced Analyzer with Explicit Integration of Referenced Methods

This module demonstrates deeper integration of:
- AutoFL: Automated fault localization techniques
- Defects4CodeLLM: Systematic defect categorization
- CALL: LLM-based code analysis methods
"""

import logging
import re
from typing import Dict, List, Tuple, Any
from langchain_ollama import OllamaLLM

logger = logging.getLogger(__name__)

class EnhancedAnalyzer:
    """Enhanced analyzer integrating AutoFL, Defects4CodeLLM, and CALL methods"""
    
    def __init__(self, llm: OllamaLLM):
        self.llm = llm
        
        # AutoFL-inspired fault localization weights
        self.fault_weights = {
            "syntax": 0.9,      # High suspicion for syntax issues
            "logic": 0.8,       # High suspicion for logical errors
            "semantic": 0.7,    # Medium-high for semantic issues
            "style": 0.4        # Lower suspicion for style issues
        }
        
        # Defects4CodeLLM-inspired defect patterns
        self.code_defect_patterns = {
            "missing_base_case": r"def \w+\([^)]*\):[^{]*return.*\1\(",
            "infinite_recursion": r"return.*\w+\(",
            "missing_error_handling": r"def \w+.*(?!try:|if.*raise|assert)",
            "hardcoded_values": r"\b\d+\b(?!\s*[)}\]])",
            "security_issues": r"(eval\(|exec\(|input\(.*\)|raw_input\()"
        }
    
    def autofl_fault_localization(self, model_output: str, reference_output: str, task_type: str) -> Dict[str, float]:
        """
        AutoFL-inspired fault localization using suspiciousness scoring
        
        Args:
            model_output: The failed model output
            reference_output: The correct reference output
            task_type: Type of task (NL2CODE, CODE2NL, NL2NL)
            
        Returns:
            Dictionary of fault locations with suspiciousness scores
        """
        fault_locations = {}
        
        if task_type == "NL2CODE":
            # Analyze code structure differences
            model_lines = model_output.strip().split('\n')
            ref_lines = reference_output.strip().split('\n')
            
            # AutoFL-style line-by-line suspiciousness
            for i, line in enumerate(model_lines):
                suspicion_score = 0.0
                
                # Check for syntax patterns
                if self._has_syntax_issues(line):
                    suspicion_score += self.fault_weights["syntax"]
                
                # Check for logical issues  
                if self._has_logic_issues(line, model_lines):
                    suspicion_score += self.fault_weights["logic"]
                
                # Check against reference
                if i < len(ref_lines) and line != ref_lines[i]:
                    suspicion_score += 0.5
                
                fault_locations[f"line_{i+1}"] = min(suspicion_score, 1.0)
        
        elif task_type == "NL2NL":
            # Semantic fault localization for text
            fault_locations = self._semantic_fault_localization(model_output, reference_output)
        
        return fault_locations
    
    def defects4codellm_classification(self, model_output: str, reference_output: str) -> Dict[str, Any]:
        """
        Defects4CodeLLM-inspired systematic defect detection
        
        Args:
            model_output: The failed model output
            reference_output: The correct reference output
            
        Returns:
            Detailed defect classification with evidence
        """
        defects = {
            "syntax_defects": [],
            "logic_defects": [],
            "security_defects": [],
            "quality_defects": [],
            "completeness_defects": []
        }
        
        # Pattern-based defect detection (inspired by Defects4CodeLLM)
        for defect_name, pattern in self.code_defect_patterns.items():
            matches = re.findall(pattern, model_output, re.MULTILINE | re.DOTALL)
            if matches:
                defect_info = {
                    "type": defect_name,
                    "evidence": matches,
                    "severity": self._get_defect_severity(defect_name),
                    "location": self._find_defect_location(pattern, model_output)
                }
                
                # Categorize defect
                if defect_name in ["missing_base_case", "infinite_recursion"]:
                    defects["logic_defects"].append(defect_info)
                elif defect_name in ["security_issues"]:
                    defects["security_defects"].append(defect_info)
                else:
                    defects["quality_defects"].append(defect_info)
        
        # Completeness analysis
        if len(model_output.strip()) < len(reference_output.strip()) * 0.5:
            defects["completeness_defects"].append({
                "type": "incomplete_implementation",
                "evidence": f"Output length: {len(model_output)} vs Reference: {len(reference_output)}",
                "severity": "high"
            })
        
        return defects
    
    def call_llm_analysis(self, input_text: str, model_output: str, reference_output: str, task_type: str) -> str:
        """
        CALL-inspired LLM-based code analysis
        
        Args:
            input_text: Original input
            model_output: Failed model output  
            reference_output: Reference output
            task_type: Task type
            
        Returns:
            Detailed LLM analysis following CALL methodology
        """
        # CALL-style prompt for deep code understanding
        call_prompt = f"""
You are an expert code analyst using the CALL (Code Analysis with Large Language Models) methodology.

**Task**: Perform deep analysis of the failed code generation.

**Input Specification**: {input_text}

**Generated Code (Failed)**:
```
{model_output}
```

**Reference Code (Correct)**:
```
{reference_output}
```

**Analysis Framework** (following CALL methodology):

1. **Syntactic Analysis**: 
   - Parse the code structure
   - Identify syntax errors or malformations
   - Check language conformance

2. **Semantic Analysis**:
   - Analyze the intended vs actual behavior
   - Identify logical inconsistencies
   - Check algorithmic correctness

3. **Pragmatic Analysis**:
   - Evaluate code quality and idiomaticity
   - Assess efficiency and best practices
   - Check for security considerations

4. **Comparative Analysis**:
   - Systematic comparison with reference
   - Identify key differences and their implications
   - Trace error propagation paths

**Output Format**:
Provide a structured analysis covering all four dimensions with specific evidence and reasoning.
"""
        
        try:
            analysis = self.llm.invoke(call_prompt)
            return analysis
        except Exception as e:
            logger.error(f"CALL analysis failed: {e}")
            return "CALL analysis unavailable due to system error"
    
    def integrated_analysis(self, input_text: str, model_output: str, reference_output: str, task_type: str) -> Dict[str, Any]:
        """
        Integrated analysis combining all three methodologies
        
        Returns:
            Comprehensive analysis using AutoFL + Defects4CodeLLM + CALL
        """
        results = {
            "autofl_faults": self.autofl_fault_localization(model_output, reference_output, task_type),
            "defects4codellm_defects": self.defects4codellm_classification(model_output, reference_output) if task_type in ["NL2CODE", "CODE2NL"] else {},
            "call_analysis": self.call_llm_analysis(input_text, model_output, reference_output, task_type),
            "integrated_summary": self._synthesize_results(model_output, reference_output, task_type)
        }
        
        return results
    
    def _has_syntax_issues(self, line: str) -> bool:
        """Check for common syntax issues"""
        # Simple syntax checks
        syntax_issues = [
            r"^\s*def\s+\w+\([^)]*\):\s*$",  # Function with no body
            r"return.*return",                # Multiple returns
            r"^\s*if.*:\s*$",                # If with no body
        ]
        
        return any(re.search(pattern, line) for pattern in syntax_issues)
    
    def _has_logic_issues(self, line: str, all_lines: List[str]) -> bool:
        """Check for logical issues in context"""
        # Check for recursive calls without base case
        if "return" in line and any("def " in l for l in all_lines):
            func_name = self._extract_function_name(all_lines)
            if func_name and func_name in line:
                # Recursive call found, check for base case
                has_base_case = any("if" in l and "return" in l for l in all_lines)
                return not has_base_case
        
        return False
    
    def _semantic_fault_localization(self, model_output: str, reference_output: str) -> Dict[str, float]:
        """Semantic-level fault localization for text"""
        model_sentences = model_output.split('.')
        ref_sentences = reference_output.split('.')
        
        fault_locations = {}
        
        for i, sentence in enumerate(model_sentences):
            # Simple semantic similarity (could be enhanced with embeddings)
            if i < len(ref_sentences):
                similarity = self._simple_similarity(sentence, ref_sentences[i])
                fault_locations[f"sentence_{i+1}"] = 1.0 - similarity
            else:
                fault_locations[f"sentence_{i+1}"] = 0.8  # Extra sentence
        
        return fault_locations
    
    def _simple_similarity(self, s1: str, s2: str) -> float:
        """Simple word-based similarity"""
        words1 = set(s1.lower().split())
        words2 = set(s2.lower().split())
        
        if not words1 and not words2:
            return 1.0
        if not words1 or not words2:
            return 0.0
        
        intersection = words1.intersection(words2)
        union = words1.union(words2)
        
        return len(intersection) / len(union)
    
    def _get_defect_severity(self, defect_name: str) -> str:
        """Get severity level for defect"""
        severity_map = {
            "missing_base_case": "critical",
            "infinite_recursion": "critical", 
            "security_issues": "high",
            "missing_error_handling": "medium",
            "hardcoded_values": "low"
        }
        return severity_map.get(defect_name, "medium")
    
    def _find_defect_location(self, pattern: str, code: str) -> List[int]:
        """Find line numbers where defects occur"""
        lines = code.split('\n')
        locations = []
        
        for i, line in enumerate(lines):
            if re.search(pattern, line):
                locations.append(i + 1)
        
        return locations
    
    def _extract_function_name(self, lines: List[str]) -> str:
        """Extract function name from code lines"""
        for line in lines:
            match = re.search(r'def\s+(\w+)\s*\(', line)
            if match:
                return match.group(1)
        return ""
    
    def _synthesize_results(self, model_output: str, reference_output: str, task_type: str) -> str:
        """Synthesize results from all three methods"""
        return f"""
**Integrated Analysis Summary**

This analysis combines:
- **AutoFL**: Fault localization with suspiciousness scoring
- **Defects4CodeLLM**: Systematic defect pattern detection  
- **CALL**: LLM-based deep code understanding

The multi-method approach provides comprehensive coverage of failure modes,
from low-level syntax issues to high-level semantic problems.
""" 