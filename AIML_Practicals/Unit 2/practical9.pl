%Experiment 9: Implement the Hill Climbing Algorithm to find the optimum solution for a numerical optimization problem.
% Objective function
f(X, Y) :-
    Y is 25 - (X - 5) * (X - 5).

% Hill Climbing Algorithm
hill_climb(X, BestX, BestY) :-
    f(X, Y),
    Right is X + 1,
    Left is X - 1,
    f(Right, RY),
    f(Left, LY),

    (RY > Y, RY >= LY ->
        hill_climb(Right, BestX, BestY);

     LY > Y ->
        hill_climb(Left, BestX, BestY);

     BestX = X,
     BestY = Y).