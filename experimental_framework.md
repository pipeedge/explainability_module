# Experimental Framework and Evaluation Protocol

## 1. Experimental Design Overview

### 1.1 Research Questions

**RQ1:** How effective is task-aware failure classification compared to universal classification?

**RQ2:** Does multi-method integration improve explanation quality over single-method approaches?

**RQ3:** What is the utility of generated recommendations for improving LLM performance?

**RQ4:** How does the framework scale across different task types and model architectures?

### 1.2 Hypotheses

**H1:** Task-specific taxonomies achieve higher classification accuracy than universal taxonomies.

**H2:** Multi-method fusion produces more comprehensive explanations than individual methods.

**H3:** Actionable recommendations lead to measurable improvements in subsequent model performance.

**H4:** The framework generalizes across different LLM architectures and task domains.

## 2. Experimental Setup

### 2.1 Dataset Construction

#### 2.1.1 NL2NL Tasks (Summarization)

**Datasets:**
- CNN/DailyMail (Hermann et al., 2015)
- XSum (Narayan et al., 2018)
- Reddit TIFU (Kim et al., 2019)

**Failure Injection Protocol:**
```python
def inject_nl2nl_failures(dataset, failure_type, injection_rate=0.3):
    """
    Inject specific failure types into NL2NL datasets
    
    Args:
        dataset: Original dataset
        failure_type: One of ['factual_inconsistency', 'hallucination', 
                             'loss_of_info', 'stylistic_mismatch']
        injection_rate: Proportion of samples to modify
    """
    failures = {
        'factual_inconsistency': inject_contradictions,
        'hallucination': inject_false_info,
        'loss_of_info': remove_key_facts,
        'stylistic_mismatch': change_style
    }
    
    return failures[failure_type](dataset, injection_rate)
```

**Metrics:**
- ROUGE-L (Lin, 2004)
- BERTScore (Zhang et al., 2019)
- Factual consistency score (Kryscinski et al., 2020)

#### 2.1.2 NL2CODE Tasks

**Datasets:**
- HumanEval (Chen et al., 2021)
- MBPP (Austin et al., 2021)
- CodeContests (Li et al., 2022)

**Failure Injection Protocol:**
```python
def inject_code_failures(dataset, failure_type, injection_rate=0.3):
    """
    Inject code-specific failures
    
    failure_type: One of ['syntax_error', 'logical_error', 
                         'inefficiency', 'security_vulnerability']
    """
    failures = {
        'syntax_error': introduce_syntax_errors,
        'logical_error': introduce_logic_bugs,
        'inefficiency': make_inefficient,
        'security_vulnerability': add_security_flaws
    }
    
    return failures[failure_type](dataset, injection_rate)
```

**Metrics:**
- Pass@k (Chen et al., 2021)
- Code execution accuracy
- Cyclomatic complexity
- Security vulnerability detection

#### 2.1.3 CODE2NL Tasks

**Datasets:**
- CodeSearchNet (Husain et al., 2019)
- Python docstring corpus
- Stack Overflow code explanations

**Failure Injection Protocol:**
```python
def inject_explanation_failures(dataset, failure_type, injection_rate=0.3):
    """
    Inject explanation-specific failures
    
    failure_type: One of ['inaccurate_description', 'incomplete_explanation', 
                         'poor_readability']
    """
    failures = {
        'inaccurate_description': introduce_inaccuracies,
        'incomplete_explanation': remove_details,
        'poor_readability': degrade_readability
    }
    
    return failures[failure_type](dataset, injection_rate)
```

**Metrics:**
- Semantic similarity (sentence-BERT)
- Completeness score (information coverage)
- Readability metrics (Flesch-Kincaid)

### 2.2 Model Selection

#### 2.2.1 Target Models (Under Evaluation)
- GPT-3.5-turbo
- Claude-2
- Llama2-70B
- CodeLlama-34B
- StarCoder-15B

#### 2.2.2 Meta-Analysis Models
- GPT-4 (primary)
- Claude-3 (secondary)
- Llama3-70B (tertiary)

### 2.3 Baseline Methods

#### 2.3.1 Traditional Explainability
```python
class TraditionalBaselines:
    def __init__(self):
        self.lime = LimeExplainer()
        self.shap = ShapExplainer()
        self.attention = AttentionVisualizer()
    
    def explain(self, model, input_text, output):
        return {
            'lime': self.lime.explain(model, input_text),
            'shap': self.shap.explain(model, input_text),
            'attention': self.attention.visualize(model, input_text)
        }
```

#### 2.3.2 Single-Method Approaches
```python
class SingleMethodBaselines:
    def __init__(self):
        self.autofl_only = AutoFLAnalyzer()
        self.defects_only = DefectsAnalyzer()
        self.call_only = CALLAnalyzer()
    
    def explain(self, input_data, model_output, reference):
        return {
            'autofl': self.autofl_only.analyze(input_data, model_output, reference),
            'defects': self.defects_only.analyze(input_data, model_output, reference),
            'call': self.call_only.analyze(input_data, model_output, reference)
        }
```

#### 2.3.3 Random and Heuristic Baselines
```python
class SimpleBaselines:
    def random_classification(self, task_type):
        """Random classification baseline"""
        categories = self.get_categories(task_type)
        return random.choice(categories)
    
    def frequency_based(self, task_type, training_data):
        """Most frequent category baseline"""
        freq_dist = Counter([sample.category for sample in training_data])
        return freq_dist.most_common(1)[0][0]
    
    def rule_based(self, input_text, model_output, reference):
        """Simple rule-based classification"""
        if len(model_output) < len(reference) * 0.5:
            return "incomplete"
        elif similarity(model_output, reference) < 0.3:
            return "major_error"
        else:
            return "minor_error"
```

## 3. Evaluation Metrics

### 3.1 Classification Metrics

#### 3.1.1 Standard Classification Metrics
```python
def compute_classification_metrics(y_true, y_pred):
    """
    Compute comprehensive classification metrics
    """
    metrics = {
        'accuracy': accuracy_score(y_true, y_pred),
        'precision_macro': precision_score(y_true, y_pred, average='macro'),
        'recall_macro': recall_score(y_true, y_pred, average='macro'),
        'f1_macro': f1_score(y_true, y_pred, average='macro'),
        'f1_weighted': f1_score(y_true, y_pred, average='weighted'),
        'confusion_matrix': confusion_matrix(y_true, y_pred),
        'classification_report': classification_report(y_true, y_pred)
    }
    
    return metrics
```

#### 3.1.2 Task-Specific Metrics
```python
def compute_task_specific_metrics(task_type, predictions, ground_truth):
    """
    Task-aware evaluation metrics
    """
    if task_type == "NL2NL":
        return {
            'factual_accuracy': compute_factual_accuracy(predictions, ground_truth),
            'hallucination_rate': compute_hallucination_rate(predictions),
            'information_preservation': compute_info_preservation(predictions, ground_truth),
            'style_consistency': compute_style_consistency(predictions, ground_truth)
        }
    elif task_type == "NL2CODE":
        return {
            'syntax_correctness': compute_syntax_correctness(predictions),
            'logical_correctness': compute_logical_correctness(predictions, ground_truth),
            'efficiency_score': compute_efficiency_score(predictions),
            'security_score': compute_security_score(predictions)
        }
    elif task_type == "CODE2NL":
        return {
            'accuracy_score': compute_description_accuracy(predictions, ground_truth),
            'completeness_score': compute_completeness(predictions, ground_truth),
            'readability_score': compute_readability(predictions)
        }
```

### 3.2 Explanation Quality Metrics

#### 3.2.1 Automated Quality Assessment
```python
class ExplanationQualityMetrics:
    def __init__(self):
        self.coherence_model = load_coherence_model()
        self.completeness_model = load_completeness_model()
        self.actionability_model = load_actionability_model()
    
    def evaluate_explanation(self, explanation, ground_truth=None):
        """
        Automated explanation quality assessment
        """
        metrics = {
            'coherence': self.compute_coherence(explanation),
            'completeness': self.compute_completeness(explanation, ground_truth),
            'actionability': self.compute_actionability(explanation),
            'specificity': self.compute_specificity(explanation),
            'readability': self.compute_readability(explanation)
        }
        
        return metrics
    
    def compute_coherence(self, explanation):
        """Measure logical flow and consistency"""
        sentences = sent_tokenize(explanation)
        coherence_scores = []
        
        for i in range(len(sentences) - 1):
            score = self.coherence_model.score(sentences[i], sentences[i+1])
            coherence_scores.append(score)
        
        return np.mean(coherence_scores)
    
    def compute_completeness(self, explanation, ground_truth):
        """Measure coverage of important aspects"""
        if ground_truth is None:
            return self.completeness_model.score(explanation)
        
        explanation_aspects = extract_aspects(explanation)
        truth_aspects = extract_aspects(ground_truth)
        
        coverage = len(explanation_aspects.intersection(truth_aspects)) / len(truth_aspects)
        return coverage
    
    def compute_actionability(self, explanation):
        """Measure practical utility of recommendations"""
        recommendations = extract_recommendations(explanation)
        actionability_scores = []
        
        for rec in recommendations:
            score = self.actionability_model.score(rec)
            actionability_scores.append(score)
        
        return np.mean(actionability_scores) if actionability_scores else 0.0
```

#### 3.2.2 Human Evaluation Protocol
```python
class HumanEvaluationProtocol:
    def __init__(self):
        self.evaluation_schema = {
            'clarity': "How clear and understandable is the explanation? (1-5)",
            'accuracy': "How accurate is the failure analysis? (1-5)",
            'completeness': "How complete is the explanation? (1-5)",
            'usefulness': "How useful are the recommendations? (1-5)",
            'overall': "Overall explanation quality (1-5)"
        }
    
    def generate_evaluation_task(self, explanation_pair):
        """
        Generate human evaluation tasks
        """
        return {
            'instruction': "Compare these two explanations and rate them on the given criteria.",
            'explanation_A': explanation_pair[0],
            'explanation_B': explanation_pair[1],
            'criteria': self.evaluation_schema,
            'questions': self.generate_questions()
        }
    
    def compute_inter_annotator_agreement(self, annotations):
        """
        Compute agreement metrics
        """
        return {
            'krippendorff_alpha': krippendorff_alpha(annotations),
            'pearson_correlation': pearson_correlation(annotations),
            'cohen_kappa': cohen_kappa(annotations)
        }
```

### 3.3 Recommendation Utility Metrics

#### 3.3.1 Improvement Measurement
```python
class RecommendationUtilityMetrics:
    def __init__(self):
        self.improvement_tracker = ImprovementTracker()
    
    def measure_recommendation_utility(self, original_performance, 
                                     improved_performance, 
                                     recommendations_applied):
        """
        Measure the utility of applied recommendations
        """
        metrics = {
            'absolute_improvement': improved_performance - original_performance,
            'relative_improvement': (improved_performance - original_performance) / original_performance,
            'recommendation_effectiveness': self.compute_effectiveness(recommendations_applied),
            'cost_benefit_ratio': self.compute_cost_benefit(recommendations_applied)
        }
        
        return metrics
    
    def compute_effectiveness(self, recommendations):
        """
        Measure how effective each recommendation was
        """
        effectiveness_scores = {}
        
        for rec_type, rec_content in recommendations.items():
            if rec_type == "prompt_engineering":
                effectiveness_scores[rec_type] = self.measure_prompt_improvement(rec_content)
            elif rec_type == "data_augmentation":
                effectiveness_scores[rec_type] = self.measure_data_improvement(rec_content)
            elif rec_type == "model_configuration":
                effectiveness_scores[rec_type] = self.measure_config_improvement(rec_content)
        
        return effectiveness_scores
```

## 4. Statistical Analysis Plan

### 4.1 Experimental Design

#### 4.1.1 Factorial Design
```
Factors:
- Task Type: {NL2NL, NL2CODE, CODE2NL}
- Method: {Proposed, Baseline1, Baseline2, ...}
- Model: {GPT-3.5, Claude-2, Llama2, ...}
- Failure Type: {Category1, Category2, ...}

Design: 3 × 5 × 5 × 4 factorial design
```

#### 4.1.2 Sample Size Calculation
```python
def calculate_sample_size(effect_size=0.3, power=0.8, alpha=0.05):
    """
    Calculate required sample size for detecting medium effect
    """
    from statsmodels.stats.power import ttest_power
    
    # For paired t-test comparing methods
    n_required = ttest_power(effect_size, power, alpha, alternative='two-sided')
    
    # Adjust for multiple comparisons (Bonferroni correction)
    n_adjusted = n_required * len(comparison_methods)
    
    return int(np.ceil(n_adjusted))

# Calculate for our experiment
sample_size = calculate_sample_size()
print(f"Required sample size per condition: {sample_size}")
```

### 4.2 Statistical Tests

#### 4.2.1 Primary Analysis
```python
class StatisticalAnalysis:
    def __init__(self):
        self.alpha = 0.05
        self.multiple_comparison_correction = "bonferroni"
    
    def primary_analysis(self, results_df):
        """
        Primary statistical analysis
        """
        # ANOVA for overall effect
        anova_results = self.perform_anova(results_df)
        
        # Post-hoc pairwise comparisons
        posthoc_results = self.perform_posthoc(results_df)
        
        # Effect size calculations
        effect_sizes = self.calculate_effect_sizes(results_df)
        
        return {
            'anova': anova_results,
            'posthoc': posthoc_results,
            'effect_sizes': effect_sizes
        }
    
    def perform_anova(self, df):
        """
        Perform factorial ANOVA
        """
        from scipy.stats import f_oneway
        from statsmodels.stats.anova import anova_lm
        from statsmodels.formula.api import ols
        
        # Fit factorial model
        model = ols('quality_score ~ C(task_type) + C(method) + C(model) + '
                   'C(task_type):C(method) + C(method):C(model)', data=df).fit()
        
        anova_table = anova_lm(model, typ=2)
        
        return anova_table
    
    def perform_posthoc(self, df):
        """
        Post-hoc pairwise comparisons with correction
        """
        from scipy.stats import ttest_rel
        from statsmodels.stats.multitest import multipletests
        
        methods = df['method'].unique()
        comparisons = []
        p_values = []
        
        for i in range(len(methods)):
            for j in range(i+1, len(methods)):
                method1_data = df[df['method'] == methods[i]]['quality_score']
                method2_data = df[df['method'] == methods[j]]['quality_score']
                
                stat, p_val = ttest_rel(method1_data, method2_data)
                comparisons.append(f"{methods[i]} vs {methods[j]}")
                p_values.append(p_val)
        
        # Multiple comparison correction
        corrected_p = multipletests(p_values, method=self.multiple_comparison_correction)[1]
        
        return pd.DataFrame({
            'comparison': comparisons,
            'p_value': p_values,
            'corrected_p': corrected_p,
            'significant': corrected_p < self.alpha
        })
```

#### 4.2.2 Secondary Analysis
```python
def secondary_analysis(results_df):
    """
    Secondary and exploratory analyses
    """
    analyses = {}
    
    # Regression analysis for prediction
    analyses['regression'] = perform_regression_analysis(results_df)
    
    # Correlation analysis
    analyses['correlation'] = perform_correlation_analysis(results_df)
    
    # Cluster analysis for method similarity
    analyses['clustering'] = perform_cluster_analysis(results_df)
    
    # Time series analysis for convergence
    analyses['convergence'] = analyze_convergence(results_df)
    
    return analyses

def perform_regression_analysis(df):
    """
    Predict explanation quality from method characteristics
    """
    from sklearn.linear_model import LinearRegression
    from sklearn.model_selection import cross_val_score
    
    # Feature engineering
    features = create_method_features(df)
    target = df['quality_score']
    
    # Cross-validated regression
    model = LinearRegression()
    cv_scores = cross_val_score(model, features, target, cv=5)
    
    return {
        'cv_r2_mean': cv_scores.mean(),
        'cv_r2_std': cv_scores.std(),
        'feature_importance': get_feature_importance(model, features, target)
    }
```

### 4.3 Results Reporting

#### 4.3.1 Tables and Figures
```python
def generate_results_tables(analysis_results):
    """
    Generate publication-ready tables
    """
    tables = {}
    
    # Main results table
    tables['main_results'] = create_main_results_table(analysis_results)
    
    # Baseline comparison table
    tables['baseline_comparison'] = create_baseline_comparison_table(analysis_results)
    
    # Ablation study table
    tables['ablation_study'] = create_ablation_table(analysis_results)
    
    # Error analysis table
    tables['error_analysis'] = create_error_analysis_table(analysis_results)
    
    return tables

def create_main_results_table(results):
    """
    Create main results table with means, std, and significance
    """
    table_data = []
    
    for task_type in ['NL2NL', 'NL2CODE', 'CODE2NL']:
        for method in ['Proposed', 'AutoFL', 'Defects4CodeLLM', 'CALL', 'Random']:
            subset = results[(results['task_type'] == task_type) & 
                           (results['method'] == method)]
            
            row = {
                'Task': task_type,
                'Method': method,
                'Accuracy': f"{subset['accuracy'].mean():.3f} ± {subset['accuracy'].std():.3f}",
                'Quality': f"{subset['quality'].mean():.3f} ± {subset['quality'].std():.3f}",
                'Utility': f"{subset['utility'].mean():.3f} ± {subset['utility'].std():.3f}"
            }
            table_data.append(row)
    
    return pd.DataFrame(table_data)
```

## 5. Validation and Robustness

### 5.1 Cross-Validation Strategy

#### 5.1.1 Nested Cross-Validation
```python
class NestedCrossValidation:
    def __init__(self, outer_folds=5, inner_folds=3):
        self.outer_folds = outer_folds
        self.inner_folds = inner_folds
    
    def validate_framework(self, data, methods):
        """
        Nested CV for unbiased performance estimation
        """
        outer_scores = []
        
        for train_idx, test_idx in self.outer_cv.split(data):
            train_data = data.iloc[train_idx]
            test_data = data.iloc[test_idx]
            
            # Inner CV for hyperparameter tuning
            best_params = self.inner_optimization(train_data, methods)
            
            # Test on outer fold
            test_score = self.evaluate_with_params(test_data, best_params)
            outer_scores.append(test_score)
        
        return {
            'mean_score': np.mean(outer_scores),
            'std_score': np.std(outer_scores),
            'confidence_interval': self.compute_ci(outer_scores)
        }
```

### 5.2 Robustness Testing

#### 5.2.1 Adversarial Evaluation
```python
class AdversarialEvaluation:
    def __init__(self):
        self.perturbation_methods = [
            'input_noise', 'paraphrase', 'typos', 'length_variation'
        ]
    
    def test_robustness(self, framework, test_cases):
        """
        Test framework robustness to input perturbations
        """
        robustness_scores = {}
        
        for perturbation in self.perturbation_methods:
            perturbed_cases = self.apply_perturbation(test_cases, perturbation)
            
            original_results = framework.analyze_batch(test_cases)
            perturbed_results = framework.analyze_batch(perturbed_cases)
            
            stability_score = self.compute_stability(original_results, perturbed_results)
            robustness_scores[perturbation] = stability_score
        
        return robustness_scores
    
    def compute_stability(self, original, perturbed):
        """
        Measure explanation stability under perturbation
        """
        classification_stability = self.classification_agreement(original, perturbed)
        analysis_similarity = self.analysis_similarity(original, perturbed)
        
        return {
            'classification_stability': classification_stability,
            'analysis_similarity': analysis_similarity,
            'overall_stability': 0.6 * classification_stability + 0.4 * analysis_similarity
        }
```

## 6. Reproducibility Protocol

### 6.1 Experimental Configuration

#### 6.1.1 Environment Setup
```yaml
# experiment_config.yaml
experiment:
  name: "llm_explainability_evaluation"
  version: "1.0"
  random_seed: 42

models:
  target_models:
    - name: "gpt-3.5-turbo"
      api_key: "${OPENAI_API_KEY}"
      temperature: 0.7
    - name: "claude-2"
      api_key: "${ANTHROPIC_API_KEY}"
      temperature: 0.7

datasets:
  nl2nl:
    - name: "cnn_dailymail"
      path: "data/cnn_dailymail"
      split: "test"
      size: 1000
  nl2code:
    - name: "humaneval"
      path: "data/humaneval"
      split: "test"
      size: 500

evaluation:
  metrics:
    - "accuracy"
    - "f1_macro"
    - "explanation_quality"
  cross_validation:
    folds: 5
    strategy: "stratified"
```

#### 6.1.2 Reproducibility Checklist
```python
class ReproducibilityChecker:
    def __init__(self):
        self.checklist = {
            'random_seeds_set': False,
            'environment_documented': False,
            'data_splits_saved': False,
            'hyperparameters_logged': False,
            'results_saved': False,
            'code_versioned': False
        }
    
    def verify_reproducibility(self, experiment):
        """
        Verify all reproducibility requirements are met
        """
        # Check random seeds
        self.checklist['random_seeds_set'] = self.check_random_seeds(experiment)
        
        # Check environment documentation
        self.checklist['environment_documented'] = self.check_environment_docs()
        
        # Check data splits
        self.checklist['data_splits_saved'] = self.check_data_splits(experiment)
        
        # Check hyperparameters
        self.checklist['hyperparameters_logged'] = self.check_hyperparameters(experiment)
        
        # Check results saving
        self.checklist['results_saved'] = self.check_results_saving(experiment)
        
        # Check code versioning
        self.checklist['code_versioned'] = self.check_code_version()
        
        return self.checklist
```

---

*This experimental framework provides comprehensive protocols for rigorous evaluation of the explainability system, ensuring reproducible and statistically sound results suitable for academic publication.* 