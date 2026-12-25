# Experiment 21: Write a Python program to handle uncertain
# reasoning by assigning and calculating confidence factors
# /probability weights to rule-based outcomes.

fever = 0.8
cough = 0.7

rule_confidence = 0.9

# IF fever AND cough THEN possible flu
confidence = min(fever, cough) * rule_confidence

print("Possible Disease: Flu")
print("Confidence Factor:", round(confidence, 2))
print("Confidence Percentage:", round(confidence * 100, 2))