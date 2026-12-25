%Experiment 11: Represent the Map-Coloring problem in Prolog as a CSP and solve it using backtracking search.
% Available colours
color(red).
color(green).
color(blue).

% Map coloring using backtracking
map_color(A, B, C, D) :-
    color(A),

    color(B),
    A \= B,

    color(C),
    A \= C,

    color(D),
    B \= D,
    C \= D.