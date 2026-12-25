# Experiment 24: Write a Python program to implement Alpha-Beta
# Pruning and demonstrate its improved efficiency over plain
# Min-Max search on a given game tree.

tree = [[3, 5], [2, 9]]

# Plain Min-Max
count1 = 0
values = []

for branch in tree:
    values.append(min(branch))
    count1 += len(branch)

print("Min-Max Result:", max(values))
print("Nodes Evaluated:", count1)

# Alpha-Beta Pruning
alpha = float("-inf")
count2 = 0

for branch in tree:
    beta = float("inf")

    for value in branch:
        count2 += 1
        beta = min(beta, value)

        if beta <= alpha:
            break

    alpha = max(alpha, beta)

print("Alpha-Beta Result:", alpha)
print("Nodes Evaluated:", count2)
print("Nodes Saved:", count1 - count2)