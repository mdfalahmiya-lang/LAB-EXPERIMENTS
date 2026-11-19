% Prolog Program for Backward Chaining
% To implement backward chaining (goal-driven reasoning) in Prolog.
% Run: swipl -s 30_backward_chaining.pl   (then type the queries at the ?- prompt)

fact(has_feathers).
fact(lays_eggs).
fact(can_fly).

% rule(Goal, ListOfSubGoals)
rule(is_bird,         [has_feathers, lays_eggs]).
rule(can_migrate,     [is_bird, can_fly]).
rule(seasonal_nester, [is_bird, can_migrate]).

prove(G) :- fact(G), !, format('~w is a known fact~n', [G]).
prove(G) :-
    rule(G, Body),
    format('To prove ~w, need ~w~n', [G, Body]),
    prove_all(Body),
    format('~w is proved~n', [G]).

prove_all([]).
prove_all([G|Gs]) :- prove(G), prove_all(Gs).
