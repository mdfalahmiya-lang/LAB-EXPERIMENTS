% Prolog Program for Best First Search
% To implement Best First Search, which always expands the open node with the smallest heuristic value h(n).
% Run: swipl -s 27_best_first_search.pl   (then type the queries at the ?- prompt)

% graph and heuristic values (estimated distance to goal g)
edge(s, a).  edge(s, b).
edge(a, c).  edge(a, d).
edge(b, e).  edge(b, f).
edge(f, g).

h(s, 10). h(a, 6). h(b, 5). h(c, 8).
h(d, 7).  h(e, 3). h(f, 2). h(g, 0).

goal(g).

best_first(Start, Path) :-
    h(Start, H0),
    search([n(H0, Start, [Start])], [], Rev),
    reverse(Rev, Path).

search([n(_, Node, Path)|_], _, Path) :- goal(Node), !.
search([n(H0, Node, Path)|Rest], Closed, Result) :-
    format('Expanding ~w (h = ~w)~n', [Node, H0]),
    findall(n(H, Next, [Next|Path]),
            ( edge(Node, Next), \+ member(Next, Closed), h(Next, H) ),
            Children),
    append(Rest, Children, Open1),
    sort(1, @=<, Open1, Open),          % lowest heuristic first
    search(Open, [Node|Closed], Result).
