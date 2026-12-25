# Experiment 20: Write a Python program (using probability
# tables or a library such as pgmpy) to implement a simple
# Bayesian Network (e.g., the Burglary-Alarm problem)
# and compute joint and posterior probabilities.

# Probability of burglary
B = 0.01

# Conditional probability table
alarm = {
    "burglary": 0.95,
    "no_burglary": 0.02
}

# Joint probability
joint = B * alarm["burglary"]

# Total probability of alarm
A = joint + (1 - B) * alarm["no_burglary"]

# Posterior probability
posterior = joint / A

print("Joint Probability:", joint)
print("Alarm Probability:", round(A, 4))
print("Posterior Probability:", round(posterior, 4))