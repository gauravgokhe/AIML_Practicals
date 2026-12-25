# Experiment 26: Write a Python program (using pandas/scikit-learn)
# to normalize numerical data using Min-Max Scaling
# and Standardization.

import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# Create a sample dataset
data = {
    "Age": [18, 20, 22, 24, 26],
    "Marks": [40, 50, 65, 80, 95],
    "Salary": [10000, 20000, 30000, 40000, 50000]
}

df = pd.DataFrame(data)

print("\n--- Original Dataset ---")
print(df)

# Create Min-Max Scaler
minmax = MinMaxScaler()

# Apply Min-Max Scaling
normalized_data = minmax.fit_transform(df)

normalized_df = pd.DataFrame(
    normalized_data,
    columns=df.columns
)

print("\n--- Min-Max Scaling ---")
print(normalized_df.round(3))

# Create Standard Scaler
scaler = StandardScaler()

# Apply Standardization
standardized_data = scaler.fit_transform(df)

standardized_df = pd.DataFrame(
    standardized_data,
    columns=df.columns
)

print("\n--- Standardization ---")
print(standardized_df.round(3))

print("\nScaling Completed Successfully!")