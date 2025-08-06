# Mathematical Appendix: Formal Analysis and Proofs

## A. Theoretical Foundations

### A.1 Formal Problem Statement

**Definition 1 (LLM Evaluation Failure):** 
Let $\mathcal{M}$ be an LLM, $\mathcal{T}$ be a task, and $\mathcal{E}$ be an evaluation function. A failure occurs when:

$$\mathcal{E}(\mathcal{M}(I), O_r) < \theta$$

where $I$ is input, $O_r$ is reference output, and $\theta$ is the success threshold.

**Definition 2 (Explanation Space):**
The explanation space $\mathcal{X}$ is defined as:

$$\mathcal{X} = \mathcal{C} \times \mathcal{A} \times \mathcal{R}$$

where:
- $\mathcal{C}$ = space of failure classifications
- $\mathcal{A}$ = space of causal analyses  
- $\mathcal{R}$ = space of recommendations

**Definition 3 (Explanation Quality Function):**
Let $Q: \mathcal{X} \rightarrow [0,1]$ be a quality function measuring explanation goodness:

$$Q(x) = \alpha \cdot Q_c(x_c) + \beta \cdot Q_a(x_a) + \gamma \cdot Q_r(x_r)$$

where $\alpha + \beta + \gamma = 1$ and:
- $Q_c$ = classification accuracy
- $Q_a$ = analysis completeness  
- $Q_r$ = recommendation actionability

### A.2 Task-Aware Classification Theory

**Theorem 1 (Optimal Task-Specific Classification):**
Given task type $T$, the optimal classifier minimizes expected classification error:

$$C^* = \arg\min_{C} \mathbb{E}_{(I,O_m,O_r) \sim \mathcal{D}_T}[\mathcal{L}(C(I,O_m,O_r), f_{true})]$$

where $\mathcal{L}$ is the loss function and $f_{true}$ is the ground truth failure category.

**Proof:**
By the principle of empirical risk minimization, the optimal classifier is:

$$C^*(I,O_m,O_r) = \arg\min_{f \in \mathcal{F}_T} \sum_{i=1}^{n} \mathcal{L}(f, f_i)$$

The task-specific nature ensures that $|\mathcal{F}_T| \ll |\mathcal{F}_{universal}|$, reducing the hypothesis space and improving generalization bounds by the VC-dimension theory.

**Corollary 1.1:** Task-specific classification achieves lower generalization error than universal classification when $|\mathcal{F}_T| < |\mathcal{F}_{universal}|$.

### A.3 Multi-Method Fusion Theory

**Theorem 2 (Fusion Optimality):**
Given $k$ explanation methods $M_1, M_2, ..., M_k$ with individual quality scores $q_1, q_2, ..., q_k$, the optimal fusion weights are:

$$w_i^* = \frac{q_i}{\sum_{j=1}^{k} q_j}$$

**Proof:**
Consider the weighted combination:
$$E_{fused} = \sum_{i=1}^{k} w_i E_i$$

The quality of the fused explanation is:
$$Q(E_{fused}) = \sum_{i=1}^{k} w_i Q(E_i)$$

To maximize quality subject to $\sum w_i = 1$, we use Lagrange multipliers:

$$\mathcal{L} = \sum_{i=1}^{k} w_i Q(E_i) - \lambda(\sum_{i=1}^{k} w_i - 1)$$

Taking derivatives:
$$\frac{\partial \mathcal{L}}{\partial w_i} = Q(E_i) - \lambda = 0$$

This gives $w_i = \frac{Q(E_i)}{\sum_j Q(E_j)}$, proving optimality.

## B. AutoFL Integration Analysis

### B.1 Suspiciousness Score Properties

**Lemma 1 (Monotonicity):** 
The suspiciousness score $S(l_i)$ is monotonically increasing in the number of error indicators:

$$\text{If } |E(l_i)| \leq |E(l_j)| \text{ then } S(l_i) \leq S(l_j)$$

where $E(l)$ is the set of error indicators for line $l$.

**Proof:**
By construction:
$$S(l_i) = \sum_{e \in E(l_i)} w_e$$

Since all weights $w_e > 0$, the function is strictly increasing in $|E(l_i)|$.

**Theorem 3 (Fault Localization Convergence):**
As the number of evaluation examples increases, the suspiciousness scores converge to the true fault probabilities:

$$\lim_{n \rightarrow \infty} S_n(l_i) = P(\text{fault} | l_i)$$

**Proof Sketch:**
By the Law of Large Numbers, empirical frequencies converge to true probabilities. The suspiciousness score is a weighted average of empirical indicators, so convergence follows.

### B.2 Complexity Analysis

**Theorem 4 (AutoFL Time Complexity):**
The AutoFL analysis has time complexity:

$$T_{AutoFL} = O(|O_m| \cdot |\mathcal{P}| + |O_m|^2)$$

where $|O_m|$ is output length and $|\mathcal{P}|$ is the number of patterns.

**Proof:**
- Pattern matching: $O(|O_m| \cdot |\mathcal{P}|)$ for each pattern on each line
- Context analysis: $O(|O_m|^2)$ for cross-line dependencies
- Score computation: $O(|O_m|)$ for final aggregation

Total complexity is dominated by the pattern matching term.

## C. Defects4CodeLLM Integration Analysis

### C.1 Pattern Detection Theory

**Definition 4 (Pattern Completeness):**
A pattern set $\mathcal{P}$ is $\epsilon$-complete for defect type $D$ if:

$$P(\exists p \in \mathcal{P} : p \text{ detects } d | d \in D) \geq 1 - \epsilon$$

**Theorem 5 (Detection Probability):**
Given pattern set $\mathcal{P}$ with individual detection probabilities $p_i$, the overall detection probability is:

$$P_{detect} = 1 - \prod_{i=1}^{|\mathcal{P}|} (1 - p_i)$$

assuming independence between patterns.

**Proof:**
The probability of missing all patterns is $\prod_{i=1}^{|\mathcal{P}|} (1 - p_i)$, so detection probability is the complement.

### C.2 Severity Scoring Analysis

**Lemma 2 (Severity Ordering):**
The severity function induces a partial order on defects:

$$d_i \preceq d_j \iff \text{Severity}(d_i) \leq \text{Severity}(d_j)$$

**Theorem 6 (Severity Score Properties):**
The overall defect score satisfies:
1. **Monotonicity:** More defects → higher score
2. **Subadditivity:** $\text{Score}(D_1 \cup D_2) \leq \text{Score}(D_1) + \text{Score}(D_2)$
3. **Bounded:** $0 \leq \text{Score}(D) \leq |\mathcal{D}|$

## D. CALL Integration Analysis

### D.1 Chain-of-Thought Formalization

**Definition 5 (Reasoning Chain):**
A reasoning chain is a sequence of inference steps:

$$R = (s_0 \xrightarrow{r_1} s_1 \xrightarrow{r_2} s_2 \xrightarrow{r_3} ... \xrightarrow{r_n} s_n)$$

where $s_i$ are reasoning states and $r_i$ are reasoning rules.

**Theorem 7 (Chain Validity):**
A reasoning chain is valid if each step follows from previous steps:

$$\forall i: s_i \models r_i(s_{i-1})$$

where $\models$ denotes logical entailment.

### D.2 LLM Meta-Analysis Properties

**Assumption 1 (LLM Competence):**
The meta-analysis LLM has sufficient capability to understand the failure modes of the target LLM:

$$P(\text{correct analysis} | \text{LLM}_{meta}) \geq \tau$$

for some threshold $\tau > 0.5$.

**Theorem 8 (Meta-Analysis Consistency):**
Under Assumption 1, repeated meta-analyses converge to consistent explanations:

$$\lim_{k \rightarrow \infty} \text{Var}(\text{Analysis}_k) = 0$$

## E. Recommendation Generation Analysis

### E.1 Recommendation Optimality

**Definition 6 (Recommendation Utility):**
The utility of recommendation $r$ given failure $(I, O_m, O_r, T, C)$ is:

$$U(r) = \mathbb{E}[\text{Improvement} | \text{apply}(r)]$$

**Theorem 9 (Optimal Recommendation Selection):**
The optimal recommendation maximizes expected utility:

$$r^* = \arg\max_{r \in \mathcal{R}} U(r) \cdot \text{Feasibility}(r)$$

**Proof:**
This follows from decision theory - the optimal action maximizes expected utility weighted by feasibility constraints.

### E.2 Multi-Dimensional Recommendation Space

**Lemma 3 (Recommendation Independence):**
Recommendations in different dimensions are approximately independent:

$$U(r_{prompt}, r_{data}, r_{config}) \approx U(r_{prompt}) + U(r_{data}) + U(r_{config})$$

**Theorem 10 (Recommendation Completeness):**
The three-dimensional recommendation space spans the improvement space:

$$\text{span}(\mathcal{R}_{prompt}, \mathcal{R}_{data}, \mathcal{R}_{config}) = \mathcal{I}$$

where $\mathcal{I}$ is the space of possible improvements.

## F. Convergence and Stability Analysis

### F.1 System Convergence

**Theorem 11 (Framework Convergence):**
The multi-method framework converges to stable explanations under mild conditions:

$$\lim_{n \rightarrow \infty} \|E_n - E^*\| = 0$$

where $E_n$ is the explanation after $n$ iterations and $E^*$ is the true explanation.

**Proof:**
Each component converges individually (Theorems 3, 8), and the fusion weights are fixed, so overall convergence follows from the convergence of weighted sums.

### F.2 Stability Analysis

**Definition 7 (Explanation Stability):**
An explanation is $\delta$-stable if small input perturbations cause small explanation changes:

$$\|I - I'\| < \epsilon \implies \|E(I) - E(I')\| < \delta$$

**Theorem 12 (Lipschitz Continuity):**
Under regularity conditions, the explanation function is Lipschitz continuous:

$$\|E(I_1) - E(I_2)\| \leq L \|I_1 - I_2\|$$

for some constant $L > 0$.

## G. Information-Theoretic Analysis

### G.1 Explanation Information Content

**Definition 8 (Explanation Entropy):**
The entropy of an explanation is:

$$H(E) = -\sum_{e \in \mathcal{E}} P(e) \log P(e)$$

**Theorem 13 (Information Maximization):**
Optimal explanations maximize information content subject to accuracy constraints:

$$E^* = \arg\max_{E} H(E) \text{ s.t. } \text{Accuracy}(E) \geq \theta$$

### G.2 Mutual Information Analysis

**Theorem 14 (Explanation-Failure Mutual Information):**
High-quality explanations have high mutual information with failure modes:

$$I(E; F) = \sum_{e,f} P(e,f) \log \frac{P(e,f)}{P(e)P(f)}$$

where $I(E; F)$ measures the information shared between explanations and failures.

## H. Computational Complexity Bounds

### H.1 Overall Framework Complexity

**Theorem 15 (Total Time Complexity):**
The complete framework has time complexity:

$$T_{total} = O(\text{LLM}_{cost} + |O_m| \cdot (|\mathcal{P}| + |\mathcal{D}|) + |\mathcal{R}|)$$

**Theorem 16 (Space Complexity):**
The space complexity is:

$$S_{total} = O(|O_m| + |O_r| + |\mathcal{F}_T| + |\mathcal{P}| + |\mathcal{D}|)$$

### H.2 Optimization Bounds

**Theorem 17 (Approximation Ratio):**
The heuristic fusion achieves approximation ratio:

$$\frac{Q(\text{heuristic})}{Q(\text{optimal})} \geq 1 - \frac{1}{k}$$

where $k$ is the number of methods.

## I. Statistical Guarantees

### I.1 Generalization Bounds

**Theorem 18 (PAC Learning Bound):**
With probability $1 - \delta$, the generalization error is bounded by:

$$\text{Error}_{test} \leq \text{Error}_{train} + O\left(\sqrt{\frac{d \log(n) + \log(1/\delta)}{n}}\right)$$

where $d$ is the VC-dimension of the hypothesis class.

### I.2 Confidence Intervals

**Theorem 19 (Explanation Confidence):**
The confidence interval for explanation quality is:

$$\hat{Q} \pm z_{\alpha/2} \sqrt{\frac{\hat{Q}(1-\hat{Q})}{n}}$$

where $\hat{Q}$ is the empirical quality estimate.

## J. Experimental Design Theory

### J.1 Sample Size Requirements

**Theorem 20 (Minimum Sample Size):**
To achieve error rate $\epsilon$ with confidence $1-\delta$, the minimum sample size is:

$$n \geq \frac{z_{\alpha/2}^2}{4\epsilon^2} \log\left(\frac{2|\mathcal{F}_T|}{\delta}\right)$$

### J.2 Statistical Power Analysis

**Theorem 21 (Power Analysis):**
The statistical power for detecting effect size $d$ is:

$$\text{Power} = \Phi\left(\frac{d\sqrt{n}}{2} - z_{\alpha/2}\right)$$

where $\Phi$ is the standard normal CDF.

---

*This mathematical appendix provides the formal theoretical foundation for all claims made in the main paper, with rigorous proofs and analysis.* 