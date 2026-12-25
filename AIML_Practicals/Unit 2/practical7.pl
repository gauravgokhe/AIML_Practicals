%Experiment 7: Implement Greedy Best-First Search in Prolog, using a heuristic function to guide node expansion toward the goal.
% Graph connections
edge(a, b).
edge(a, c).
edge(b, d).
edge(b, e).
edge(c, f).
edge(e, g).
edge(f, g).

% Heuristic values
h(a, 6).
h(b, 4).
h(c, 3).
h(d, 5).
h(e, 2).
h(f, 1).
h(g, 0).

% Greedy Best-First Search
greedy(Start, Goal, Path) :-
    h(Start, H),
    best_first([H-[Start]], Goal, RevPath),
    reverse(RevPath, Path).

% Goal condition
best_first([_-[Goal|Rest]|_], Goal, [Goal|Rest]).

% Expand and sort nodes
best_first([_-[Node|Rest]|Open], Goal, Path) :-
    findall(H-[Next,Node|Rest],
        (edge(Node, Next),
         \+ member(Next, [Node|Rest]),
         h(Next, H)),
        Children),
    append(Open, Children, NewOpen),
    keysort(NewOpen, Sorted),
    best_first(Sorted, Goal, Path).