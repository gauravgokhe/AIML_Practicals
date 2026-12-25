# Experiment 27: Write a Python program for Student Exam Performance
# Prediction using attendance and internal assessment scores
# (rule-based or simple classifier).

# Function to predict student performance
def predict_performance(attendance, marks):

    if attendance < 75:
        return "Fail"

    elif marks >= 80:
        return "Excellent"

    elif marks >= 60:
        return "Good"

    elif marks >= 40:
        return "Pass"

    else:
        return "Fail"


print("--- Student Performance Prediction ---")

n = int(input("Enter number of students: "))

for i in range(n):

    print("\nStudent", i + 1)

    name = input("Enter student name: ")
    attendance = float(input("Enter attendance percentage: "))
    marks = float(input("Enter internal marks out of 100: "))

    if 0 <= attendance <= 100 and 0 <= marks <= 100:

        result = predict_performance(attendance, marks)

        print("\n--- Performance Report ---")
        print("Name:", name)
        print("Attendance:", attendance, "%")
        print("Internal Marks:", marks)
        print("Predicted Performance:", result)

    else:
        print("Invalid attendance or marks.")

print("\nPerformance Prediction Completed!")