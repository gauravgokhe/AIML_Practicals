# Experiment 30: Write a Python program to implement a simple
# distance-based or rule-based classification algorithm for a
# Loan Approval system and evaluate it using precision,
# recall, and F1-score.

from sklearn.metrics import precision_score, recall_score, f1_score

# Sample applicant dataset
names = ["Amit", "Rahul", "Neha", "Riya", "Karan", "Priya"]
income = [20000, 45000, 50000, 15000, 35000, 40000]
credit_score = [600, 750, 800, 550, 650, 720]

# Actual results: 1 = Approved, 0 = Rejected
actual = [0, 1, 1, 0, 1, 1]

predicted = []

# Function for rule-based classification
def loan_approval(salary, score):
    if salary >= 30000 and score >= 700:
        return 1
    else:
        return 0


print("--- Loan Approval System ---")

for i in range(len(names)):

    result = loan_approval(income[i], credit_score[i])
    predicted.append(result)

    print("\nApplicant:", names[i])
    print("Monthly Income:", income[i])
    print("Credit Score:", credit_score[i])

    if result == 1:
        print("Loan Status: Approved")
    else:
        print("Loan Status: Rejected")

# Evaluate classification performance
precision = precision_score(actual, predicted)
recall = recall_score(actual, predicted)
f1 = f1_score(actual, predicted)

print("\n--- Evaluation Results ---")
print("Precision:", round(precision, 3))
print("Recall:", round(recall, 3))
print("F1-Score:", round(f1, 3))