# Experiment 19: Write a Python program to calculate conditional
# and posterior probabilities using Bayes' Theorem for a given
# diagnostic scenario.

p_disease = 0.01
p_positive_disease = 0.90
p_positive_no_disease = 0.05

p_no_disease = 1 - p_disease

p_positive = (p_positive_disease * p_disease +
              p_positive_no_disease * p_no_disease)

posterior = (p_positive_disease * p_disease) / p_positive

print("Conditional Probability:", p_positive_disease)
print("Probability of Positive Test:", p_positive)
print("Posterior Probability:", round(posterior, 4))