%Experiment 10: Implement Simulated Annealing in Prolog and compare its ability to escape local optima against plain Hill Climbing.
:- use_module(library(random)).

% Objective function values
f(0, 2).
f(1, 5).
f(2, 8).
f(3, 4).
f(4, 6).
f(5, 10).
f(6, 15).
f(7, 12).

% Generate neighbouring solutions
neighbor(X, N) :-
    (N is X + 1; N is X - 1),
    between(0, 7, N).

% Hill Climbing
hill(X, Best) :-
    f(X, Y),
    (neighbor(X, N), f(N, NY), NY > Y ->
        hill(N, Best);
        Best = X).

% Simulated Annealing
anneal(X, T, B, Best) :-
    (T < 0.01 ->
        Best = B;
        findall(N, neighbor(X, N), L),
        random_member(N, L),
        f(X, Y),
        f(N, NY),
        D is NY - Y,
        P is exp(min(0, D / T)),
        R is random_float,

        (R < P -> Next = N; Next = X),

        f(Next, V),
        f(B, BV),
        (V > BV -> NB = Next; NB = B),

        NT is T * 0.95,
        anneal(Next, NT, NB, Best)).