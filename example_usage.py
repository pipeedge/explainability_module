"""
Example Usage of the LLM Evaluation Explainability System

This script demonstrates how to use the explainability system with different
task types and failure scenarios.
"""

import json
import logging
from explainability_system import ExplainabilitySystem, EvaluationData

# Configure logging to see the system in action
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def create_nl2nl_example():
    """Create an example NL2NL (summarization) failure case"""
    return EvaluationData(
        input_id="NL2NL_001",
        task_type="NL2NL",
        input_text="""
The Amazon rainforest, also known as Amazonia, is a moist broadleaf tropical rainforest 
in the Amazon biome that covers most of the Amazon basin of South America. This basin 
encompasses 7,000,000 km² (2,700,000 sq mi), of which 5,500,000 km² (2,100,000 sq mi) 
are covered by the rainforest. This region includes territory belonging to nine nations 
and 3,344 formally acknowledged indigenous territories. The majority of the forest is 
contained within Brazil, with 60% of the rainforest, followed by Peru with 13%, 
Colombia with 10%, and with minor amounts in Bolivia, Ecuador, French Guiana, Guyana, 
Suriname, and Venezuela. The Amazon represents over half of the planet's remaining 
rainforest, and comprises the largest and most biodiverse tract of tropical rainforest 
in the world, with an estimated 390 billion individual trees divided into 16,000 species.
        """.strip(),
        model_output="""
The Amazon rainforest is located in South America and covers about 7 million square 
kilometers. It's mostly in Brazil and has lots of trees and animals. The forest is 
important for the environment and contains many different species of plants and animals 
that live nowhere else on Earth.
        """.strip(),
        reference_output="""
The Amazon rainforest covers 7,000,000 km² across South America, with 5,500,000 km² 
of actual rainforest. It spans nine countries, with Brazil containing 60%, Peru 13%, 
and Colombia 10%. The Amazon represents over half of Earth's remaining rainforest and 
is the world's largest tropical rainforest, containing an estimated 390 billion trees 
across 16,000 species and 3,344 indigenous territories.
        """.strip()
    )

def create_nl2code_example():
    """Create an example NL2CODE failure case"""
    return EvaluationData(
        input_id="NL2CODE_001",
        task_type="NL2CODE",
        input_text="Write a Python function to calculate the factorial of a number, handling edge cases for negative numbers and zero.",
        model_output="""
def factorial(n):
    return n * factorial(n-1)
        """.strip(),
        reference_output="""
def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial(n-1)
        """.strip()
    )

def create_code2nl_example():
    """Create an example CODE2NL failure case"""
    return EvaluationData(
        input_id="CODE2NL_001",
        task_type="CODE2NL",
        input_text="""
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1
        """.strip(),
        model_output="""
This function searches for a number in a list.
        """.strip(),
        reference_output="""
This function implements binary search to find a target value in a sorted array. 
It takes two parameters: 'arr' (a sorted array) and 'target' (the value to find). 
The algorithm maintains two pointers (left and right) and repeatedly narrows the 
search space by comparing the middle element with the target. It returns the index 
of the target if found, or -1 if not found. The time complexity is O(log n) and 
requires the input array to be sorted.
        """.strip()
    )

def run_example_analysis(evaluation_data: EvaluationData, system: ExplainabilitySystem):
    """Run analysis for a single example and display results"""
    print(f"\n{'='*60}")
    print(f"ANALYZING: {evaluation_data.input_id} ({evaluation_data.task_type})")
    print(f"{'='*60}")
    
    try:
        # Perform the analysis
        report = system.analyze_and_report(evaluation_data, save_to_file=True)
        
        # Display a summary
        print(f"\n✅ Analysis completed for {evaluation_data.input_id}")
        print(f"📁 Full report saved as: explainability_report_{evaluation_data.input_id}.md")
        
        # Show a brief preview of the report
        lines = report.split('\n')
        summary_lines = []
        in_summary = False
        
        for line in lines:
            if "## 1. Summary" in line:
                in_summary = True
            elif line.startswith("## 2.") or line.startswith("---"):
                if in_summary:
                    break
            
            if in_summary:
                summary_lines.append(line)
        
        print("\n📋 SUMMARY:")
        print('\n'.join(summary_lines[:10]))  # Show first 10 lines of summary
        
    except Exception as e:
        print(f"❌ Error analyzing {evaluation_data.input_id}: {str(e)}")

def demonstrate_batch_analysis():
    """Demonstrate batch analysis of multiple examples"""
    print("\n" + "="*80)
    print("BATCH ANALYSIS DEMONSTRATION")
    print("="*80)
    
    # Initialize the system
    system = ExplainabilitySystem()
    
    # Create test cases
    examples = [
        create_nl2nl_example(),
        create_nl2code_example(),
        create_code2nl_example()
    ]
    
    results = []
    
    for example in examples:
        try:
            analysis_results = system.analyze_failure(example)
            results.append(analysis_results)
            print(f"✅ {example.input_id}: {analysis_results['failure_category']}")
        except Exception as e:
            print(f"❌ {example.input_id}: Error - {str(e)}")
    
    # Generate a summary report
    if results:
        print(f"\n📊 BATCH SUMMARY:")
        print(f"Total analyses: {len(results)}")
        
        failure_categories = {}
        for result in results:
            category = result['failure_category']
            failure_categories[category] = failure_categories.get(category, 0) + 1
        
        print("Failure categories:")
        for category, count in failure_categories.items():
            print(f"  - {category}: {count}")

def main():
    """Main demonstration function"""
    print("🚀 LLM Evaluation Explainability System Demo")
    print("=" * 50)
    
    # Initialize the system
    print("Initializing system...")
    try:
        system = ExplainabilitySystem()
        print("✅ System initialized successfully!")
    except Exception as e:
        print(f"❌ Failed to initialize system: {str(e)}")
        print("Please check your Ollama server configuration.")
        return
    
    # Run individual examples
    examples = [
        ("NL2NL Example (Summarization)", create_nl2nl_example()),
        ("NL2CODE Example (Code Generation)", create_nl2code_example()),
        ("CODE2NL Example (Code Documentation)", create_code2nl_example())
    ]
    
    for description, example in examples:
        print(f"\n🔍 Running {description}...")
        run_example_analysis(example, system)
    
    # Run batch analysis demonstration
    demonstrate_batch_analysis()
    
    print(f"\n🎉 Demo completed! Check the generated report files.")
    print("Files generated:")
    print("  - explainability_report_NL2NL_001.md")
    print("  - explainability_report_NL2CODE_001.md") 
    print("  - explainability_report_CODE2NL_001.md")

if __name__ == "__main__":
    main() 