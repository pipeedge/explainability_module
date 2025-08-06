"""
Test Script for LLM Evaluation Explainability System

This script performs basic tests to verify that all system components
are working correctly.
"""

import sys
import logging
from explainability_system import ExplainabilitySystem, EvaluationData

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

def test_system_initialization():
    """Test that the system can be initialized"""
    print("🧪 Testing system initialization...")
    try:
        system = ExplainabilitySystem()
        print("✅ System initialized successfully")
        return system
    except Exception as e:
        print(f"❌ System initialization failed: {str(e)}")
        return None

def test_evaluation_data_creation():
    """Test that evaluation data can be created"""
    print("🧪 Testing evaluation data creation...")
    try:
        data = EvaluationData(
            input_id="test_001",
            task_type="NL2CODE",
            input_text="Write a hello world function",
            model_output="print('hello')",
            reference_output="def hello_world():\n    print('Hello, World!')"
        )
        print("✅ Evaluation data created successfully")
        return data
    except Exception as e:
        print(f"❌ Evaluation data creation failed: {str(e)}")
        return None

def test_failure_classifier(system, evaluation_data):
    """Test the failure classifier component"""
    print("🧪 Testing failure classifier...")
    try:
        failure_category = system.failure_classifier.classify(evaluation_data)
        print(f"✅ Failure classified as: {failure_category}")
        return failure_category
    except Exception as e:
        print(f"❌ Failure classification failed: {str(e)}")
        return None

def test_root_cause_analyzer(system, evaluation_data, failure_category):
    """Test the root cause analyzer component"""
    print("🧪 Testing root cause analyzer...")
    try:
        root_cause = system.root_cause_analyzer.analyze(evaluation_data, failure_category)
        print("✅ Root cause analysis completed")
        print(f"   Analysis length: {len(root_cause)} characters")
        return root_cause
    except Exception as e:
        print(f"❌ Root cause analysis failed: {str(e)}")
        return None

def test_recommendation_engine(system, evaluation_data, failure_category, root_cause):
    """Test the recommendation engine component"""
    print("🧪 Testing recommendation engine...")
    try:
        recommendations = system.recommendation_engine.generate_recommendations(
            evaluation_data, failure_category, root_cause
        )
        print("✅ Recommendations generated")
        print(f"   Recommendations length: {len(recommendations)} characters")
        return recommendations
    except Exception as e:
        print(f"❌ Recommendation generation failed: {str(e)}")
        return None

def test_report_generation(system, evaluation_data):
    """Test the complete report generation"""
    print("🧪 Testing complete report generation...")
    try:
        analysis_results = system.analyze_failure(evaluation_data)
        report = system.generate_report(analysis_results)
        print("✅ Complete report generated")
        print(f"   Report length: {len(report)} characters")
        return True
    except Exception as e:
        print(f"❌ Report generation failed: {str(e)}")
        return False

def test_component_validation():
    """Test component validation methods"""
    print("🧪 Testing component validation...")
    
    # Test failure classifier categories
    from failure_classifier import FailureClassifier
    from langchain_ollama import OllamaLLM
    
    try:
        llm = OllamaLLM(base_url="http://10.33.205.34:11112", model="llama3.1:70b", timeout=100)
        classifier = FailureClassifier(llm)
        
        categories = classifier.get_available_categories("NL2CODE")
        print(f"✅ Available NL2CODE categories: {len(categories)}")
        
        categories = classifier.get_available_categories("NL2NL")
        print(f"✅ Available NL2NL categories: {len(categories)}")
        
        categories = classifier.get_available_categories("CODE2NL")
        print(f"✅ Available CODE2NL categories: {len(categories)}")
        
        return True
    except Exception as e:
        print(f"❌ Component validation failed: {str(e)}")
        return False

def run_basic_tests():
    """Run basic functionality tests without LLM calls"""
    print("🧪 Running basic tests (no LLM calls)...")
    
    # Test evaluation data creation
    evaluation_data = test_evaluation_data_creation()
    if not evaluation_data:
        return False
    
    # Test component validation
    if not test_component_validation():
        return False
    
    print("✅ Basic tests passed")
    return True

def run_full_tests():
    """Run complete system tests (requires LLM)"""
    print("🧪 Running full system tests (requires LLM connection)...")
    
    # Test system initialization
    system = test_system_initialization()
    if not system:
        return False
    
    # Test evaluation data creation
    evaluation_data = test_evaluation_data_creation()
    if not evaluation_data:
        return False
    
    # Test individual components
    failure_category = test_failure_classifier(system, evaluation_data)
    if not failure_category:
        return False
    
    root_cause = test_root_cause_analyzer(system, evaluation_data, failure_category)
    if not root_cause:
        return False
    
    recommendations = test_recommendation_engine(system, evaluation_data, failure_category, root_cause)
    if not recommendations:
        return False
    
    # Test complete report generation
    if not test_report_generation(system, evaluation_data):
        return False
    
    print("✅ All tests passed!")
    return True

def main():
    """Main test function"""
    print("🚀 LLM Evaluation Explainability System Tests")
    print("=" * 50)
    
    # Run basic tests first
    if not run_basic_tests():
        print("❌ Basic tests failed. Exiting.")
        sys.exit(1)
    
    # Ask user if they want to run full tests
    print("\n" + "=" * 50)
    response = input("Run full tests (requires LLM connection)? [y/N]: ").strip().lower()
    
    if response in ['y', 'yes']:
        if run_full_tests():
            print("\n🎉 All tests completed successfully!")
            print("The system is ready for use.")
        else:
            print("\n❌ Some tests failed.")
            print("Check your LLM configuration and try again.")
            sys.exit(1)
    else:
        print("\n✅ Basic tests completed successfully!")
        print("Run with LLM connection for full testing.")

if __name__ == "__main__":
    main() 