# Experiment 23: Write a Python program to implement a 3x3
# Tic-Tac-Toe game-playing agent using the Min-Max algorithm
# (adversarial search).

board = ["X", "O", "X",
         "O", "X", " ",
         " ", " ", "O"]

wins = [(0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)]

def winner(p):
    return any(board[a] == board[b] == board[c] == p
               for a, b, c in wins)

def minimax(maximizing):
    if winner("X"):
        return 1
    if winner("O"):
        return -1
    if " " not in board:
        return 0

    scores = []

    for i in range(9):
        if board[i] == " ":
            board[i] = "X" if maximizing else "O"
            scores.append(minimax(not maximizing))
            board[i] = " "

    return max(scores) if maximizing else min(scores)

best = -2
move = -1

for i in range(9):
    if board[i] == " ":
        board[i] = "X"
        score = minimax(False)
        board[i] = " "

        if score > best:
            best = score
            move = i

board[move] = "X"

print("Best Position:", move + 1)

for i in range(0, 9, 3):
    print(board[i:i+3])