Insurance Company Classifier

-----OVERVIEW-----

This project tackles a real-world classification problem: assigning companies to a static insurance taxonomy based on heterogeneous company data.

The dataset contains a mix of:

-unstructured text (descriptions),

-semi-structured signals (business tags),

-and structured categorical fields (sector, category, niche).

There is no ground truth, and the insurance taxonomy covers only a small subset of all possible industries.
Because of this, the main challenge is not model accuracy, but deciding when not to classify.
My focus throughout this project was to solve the actual problem, not to over-engineer a solution.

KEY IDEA:
Companies can be semantically similar while being completely irrelevant from an insurance taxonomy perspective.
Because of this, I deliberately avoided using embeddings or similarity scores as a classification mechanism.
Instead, I built a rule-based, hierarchical classifier that prioritizes structured business signals and explicitly supports out-of-scope outcomes.

INITIAL SEMANTIC ANALYSIS
Before implementing the classifier, I performed a semantic consistency analysis across the dataset.
Using sentence embeddings, I compared:

-description ↔ niche

-description ↔ category

-business_tags ↔ niche
This step was used only for analysis, not for decision-making.

What I observed:
Average semantic similarity between description and niche/category is moderate, with high variance. Many companies show high semantic similarity while being clearly outside the insurance taxonomy (e.g. manufacturing, software platforms). Other companies have low semantic similarity but very clear, reliable categories. This confirmed that semantic similarity alone would lead to forced and incorrect classifications.That analysis directly informed my design choice:

-embeddings are useful for understanding the data, but unsafe as a classifier in this context.

FINAL CLASSIFICATION STRATEGY
I implemented a hierarchical, rule-based approach:

1.Niche (primary signal)
The most granular and domain-specific field.
If niche clearly maps to an insurance activity, classification stops here.

2.Category (fallback)
Used only when niche is too generic or uninformative.

3.Out of scope
If neither field indicates insurance relevance, the company is explicitly marked as out of scope.

This avoids over-classification and preserves precision.

VALIDATION APPROACH
1.Coverage analysis
Most companies are correctly identified as out of scope, reflecting the narrow scope of the taxonomy.

2.Manual stratified review
Random samples per label were manually checked against niche/category/description.

3.Consistency checks
I verified cases where semantic similarity and structured fields disagreed, confirming that structured signals were more reliable.

This approach aligns with real-world validation in business-driven classification systems.

SCALABILITY & PRACTICALITY
-linear time complexity (O(n))
-no training or retraining required
-fully explainable decisions
-easy to extend with new rules or taxonomy updates

FINAL NOTES

I intentionally chose clarity, precision, and correctness over algorithmic complexity.

The semantic analysis step was critical in demonstrating why a purely NLP-based approach would be misleading in this context, and it directly shaped the final design.

This project reflects how I approach engineering problems:
understand the data, challenge assumptions, and build what actually makes sense.