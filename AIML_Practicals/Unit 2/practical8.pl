%Experiment 8: Implement the A* Search algorithm in Prolog, combining path cost (g) and heuristic estimate (h) to find the optimal path.
% Graph connections with cost
edge(a, b, 1).
edge(a, c, 4).
edge(b, d, 5).
edge(b, e, 2).
edge(c, f, 3).
edge(e, g, 3).
edge(f, g, 2).

% Heuristic values
h(a, 5).
h(b, 4).
h(c, 3).
h(d, 5).
h(e, 2).
h(f, 1).
h(g, 0).

% A* Search
astar(Start, Goal, Path, Cost) :-
    h(Start, H),
    search([H-(0-[Start])], Goal, RevPath, Cost),
    reverse(RevPath, Path).

% Goal condition
search([_-(G-[Goal|Rest])|_], Goal, [Goal|Rest], G).

% Expand neighbouring nodes
search([_-(G-[Node|Rest])|Open], Goal, Path, Cost) :-
    findall(F-(G1-[Next,Node|Rest]),
        (edge(Node, Next, C),
         \+ member(Next, [Node|Rest]),
         G1 is G + C,
         h(Next, H),
         F is G1 + H),
        Children),
    append(Open, Children, NewOpen),
    keysort(NewOpen, Sorted),
    search(Sorted, Goal, Path, Cost).