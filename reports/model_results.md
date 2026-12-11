# Churn Model Results

## Setup
- Churn definition: no purchase in the 60 days after the cutoff date (2011-10-10).
- Customers: 5,518 (3,482 churned, 63.1%). Split: 80% train, 20% test (stratified).
- Features: recency, frequency, monetary, average order value, unique products, total items, tenure days, active span days. All built from purchases before the cutoff.

## Results on the test set

| Model | ROC-AUC | Precision | Recall | F1 |
| --- | --- | --- | --- | --- |
| Logistic Regression | ... | ... | ... | ... |
| Random Forest | ... | ... | ... | ... |

Target: ROC-AUC of at least 0.75.

## Findings
- Best model: ...
- Most important features: ...
- Business use: contact the customers with the highest churn probability first, starting with the most valuable ones.

## Limits
- Probabilities come from one cutoff date (2011-10-10), so they show the situation at that date.
- Customers with no customer ID are not included.