# Experiment 29: Write a Python program to calculate the accuracy
# of a classifier using a confusion matrix (True Positive,
# True Negative, False Positive, False Negative) and display
# the accuracy percentage.

print("--- Confusion Matrix Calculator ---")

# Accept confusion matrix values
TP = int(input("Enter True Positive: "))
TN = int(input("Enter True Negative: "))
FP = int(input("Enter False Positive: "))
FN = int(input("Enter False Negative: "))

# Check whether values are valid
if min(TP, TN, FP, FN) < 0:
    print("Values cannot be negative.")

else:

    # Calculate total and correct predictions
    total = TP + TN + FP + FN
    correct = TP + TN
    incorrect = FP + FN

    if total == 0:
        print("Total predictions cannot be zero.")

    else:

        accuracy = correct / total
        percentage = accuracy * 100

        print("\n--- Confusion Matrix ---")
        print("                 Predicted")
        print("                 Positive  Negative")
        print("Actual Positive ", TP, "       ", FN)
        print("Actual Negative ", FP, "       ", TN)

        print("\n--- Classifier Report ---")
        print("Total Predictions:", total)
        print("Correct Predictions:", correct)
        print("Incorrect Predictions:", incorrect)
        print("Accuracy:", round(accuracy, 4))
        print("Accuracy Percentage:", round(percentage, 2), "%")