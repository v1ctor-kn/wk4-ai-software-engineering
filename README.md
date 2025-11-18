Q1: How AI-driven code generation tools (e.g., GitHub Copilot) reduce development time. What are their limitations?
AI code assistants reduce developer time by: (a) auto-completing boilerplate and repetitive code, (b) suggesting idiomatic usage of libraries and APIs, (c) surfacing likely fixes and snippets during explorative coding, and (d) accelerating prototyping. They increase velocity in small tasks (tests, data munging, CRUD endpoints) and can reduce context switching by keeping suggestions inline.
Limitations: (1) hallucination — suggestions may compile but be logically incorrect or insecure; (2) lack of project-specific context — suggestions can ignore architecture or constraints; (3) bias toward common patterns — may propagate anti-patterns; (4) licensing / IP concerns for generated snippets; (5) over-reliance reduces learning: developers may accept suboptimal code. So use them as assistants, not autopilots — always review, test, and adapt suggestions.
Q2: Compare supervised and unsupervised learning in automated bug detection.
Supervised approaches train on labeled examples (buggy vs non-buggy code lines/commits). They can achieve high precision when labeled data quality is good, and support predictive alerts (e.g., classifiers on static-analysis features, test-failure signals). Requirements: annotated historical bugs, class balance, feature engineering.
 Unsupervised methods detect anomalies or patterns without labels (e.g., clustering similar code, or anomaly detection on runtime metrics, unusual commit patterns). They find novel or previously unseen bug types but produce more false positives and require careful thresholding. Hybrid approaches (unsupervised to find candidates, then human-labeling for supervised retraining) work well.

Q3: Why is bias mitigation critical when using AI for UX personalization?
Personalization shapes content, pricing, offers and can amplify biases. If training data reflects historical under- or over-servicing of groups, the personalization model can systematically disadvantage users (e.g., fewer promotions to certain demographics, worse recommendations). This harms fairness, customer retention and legal compliance. Mitigation ensures equitable experience, preserves brand trust, and prevents feedback loops where biased personalization creates skewed future data. Techniques: fairness-aware training, group-aware evaluation, human review, and monitoring.

2. Case Study Analysis — AI in DevOps: Automating Deployment Pipelines
How AIOps improves deployment efficiency? Two examples
Automated root-cause triage and rollbacks
 AIOps platforms analyze telemetry (logs, traces, metrics) in real time, detect anomalies after a deployment, and correlate them to recent commits or infra changes. Example: when latency spikes post-deploy, the system automatically highlights the most suspicious service/commit via causal inference and triggers an automated rollback or throttled canary rollouts. This reduces mean-time-to-detect and recover (MTTD/MTTR) and prevents extended outages.


Dynamic pipeline optimization (canary & progressive rollout automation)
 AIOps can learn safe rollout policies by analyzing historical deployments and user impact. It orchestrates progressive delivery: auto-adjusting canary sizes, pausing rollouts when health signals degrade, and auto-promoting when metrics meet thresholds. This reduces manual gates, speeds deployments with lower risk, and frees SREs to focus on strategic work.





Task 1 — AI-Powered Code Completion
Both implementations rely on Python’s built-in sorted() and therefore share the same time complexity: O(nlog⁡n)O(n \log n)O(nlogn) comparisons for nnn items (plus cost of key extraction). The manual version uses dict.get() and returns tuples (missing_flag, value) so that dictionaries missing the key are placed after those with a value; this fails softly, preserving execution but potentially hiding data quality issues. It is convenient for exploratory scripts where not all records contain the key.
The AI-suggested version, by contrast, enforces strictness: it attempts direct key access and raises a clear ValueError if a key is absent, making failures explicit and easier to debug in production pipelines. Defensive behavior (explicit error) is preferable for data pipelines and services where silent mis-sorting would cause downstream business logic errors. From an efficiency standpoint, both implementations are equivalent; the difference is in robustness and operational semantics — one fails quietly and tolerates missing data, the other fails loudly and prompts immediate correction. In most production contexts, the AI-suggested strict version is more maintainable because it enforces data contracts; the manual tolerant version is useful when graceful degradation is desired. Therefore recommend the AI variant for production code and the manual variant for exploratory data analysis.
Task3
How labels were created 
Because the breast cancer dataset originally labels diagnosis (benign/malignant), I create synthetic priority labels using tertiles of a continuous tumor measurement (e.g., radius). This is a reasonable method to emulate a 3-level priority task when the original dataset lacks explicit priority labels. For a real allocation problem, use real priority labels or map domain features using stakeholder rules.
Evaluation expected outputs
Run the notebook locally. You will see printed Accuracy and F1 (macro) scores and the classification report. Example ranges (will vary by dataset): Accuracy: 0.80–0.95, F1 (macro): 0.75–0.92 for balanced engineered datasets. Report these numbers in your deliverable.

Part 3 — Ethical Reflection (10%)
Potential biases in the dataset and deployed model
Label proxy bias: Mapping clinical measures to priority (tertiles) can encode arbitrary thresholds that disadvantage cases near cutoffs.


Underrepresented groups: If certain teams, demographics, or product lines are underrepresented, the model will be less accurate for them — leading to systematically lower priority assignments.


Historical process bias: If past human prioritization reflected operational/organizational biases (e.g., favoring certain teams), the model will learn and perpetuate those preferences.


Sampling and measurement bias: Missingness correlated with outcome (e.g., some teams log issues differently) will skew learning.


How IBM AI Fairness 360 (AIF360) could help
Bias detection metrics: Use disparate impact, equal opportunity difference, and demographic parity to quantify fairness across groups (teams, product lines).


Pre-processing mitigations: Reweighing or disparate impact remover to adjust training data distribution to reduce bias before model training.


In-processing: Use adversarial debiasing or constraints during training to enforce fairness metrics while optimizing accuracy.


Post-processing: Calibrated equalized odds or reject option classification that modifies predictions to meet fairness goals.


Pipeline integration: AIF360 supports evaluation dashboards and unit tests so fairness checks run as part of CI/CD, preventing biased models from deploying.


Recommendation: instrument the model pipeline with fairness tests and monitoring, hold periodic audits, and involve stakeholders in defining acceptable fairness trade-offs.


