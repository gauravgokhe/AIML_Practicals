# Experiment 28: Write a Python program to demonstrate the
# Bias-Variance tradeoff by testing a classifier with
# varying complexity/thresholds.

from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split

# Load the Iris dataset
iris = load_iris()

X = iris.data
y = iris.target

# Divide data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.30, random_state=42
)

# Different levels of model complexity
depths = [1, 2, 3, 5, 10]

print("--- Bias-Variance Tradeoff ---")

for depth in depths:

    # Create a Decision Tree model
    model = DecisionTreeClassifier(
        max_depth=depth, random_state=42
    )

    # Train the model
    model.fit(X_train, y_train)

    # Calculate accuracy
    train_accuracy = model.score(X_train, y_train)
    test_accuracy = model.score(X_test, y_test)

    print("\nTree Depth:", depth)
    print("Training Accuracy:", round(train_accuracy * 100, 2), "%")
    print("Testing Accuracy:", round(test_accuracy * 100, 2), "%")

    if train_accuracy < 0.80:
        print("Possible Underfitting")
    elif train_accuracy - test_accuracy > 0.10:
        print("Possible Overfitting")
    else:
        print("Reasonable Model Performance")