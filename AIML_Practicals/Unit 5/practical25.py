# Experiment 25: Write a Python program (using scikit-learn or NumPy)
# to compute probabilities using the Naive Bayes Classification
# approach for a small dataset.

from sklearn.naive_bayes import GaussianNB

# Dataset: Study hours and attendance percentage
X = [
    [2, 50],
    [3, 55],
    [4, 60],
    [5, 70],
    [6, 80],
    [7, 85],
    [8, 90],
    [9, 95]
]

# 0 represents Fail and 1 represents Pass
y = [0, 0, 0, 1, 1, 1, 1, 1]

# Create and train the model
model = GaussianNB()
model.fit(X, y)

# Accept input from the user
hours = float(input("Enter study hours: "))
attendance = float(input("Enter attendance percentage: "))

student = [[hours, attendance]]

# Predict the result and probabilities
prediction = model.predict(student)
probability = model.predict_proba(student)

print("\n--- Naive Bayes Classification ---")
print("Study Hours:", hours)
print("Attendance:", attendance, "%")

if prediction[0] == 1:
    print("Predicted Result: Pass")
else:
    print("Predicted Result: Fail")

print("Probability of Fail:", round(probability[0][0], 4))
print("Probability of Pass:", round(probability[0][1], 4))