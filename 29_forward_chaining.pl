% Prolog Program for Forward Chaining
% To implement forward chaining (data-driven reasoning) in Prolog.
% Run: swipl -s 29_forward_chaining.pl   (then type the queries at the ?- prompt)

:- dynamic known/1.

known(has_feathers).
known(lays_eggs).
known(can_fly).

% rule(ListOfConditions, Conclusion)
rule([has_feathers],             is_bird).
rule([is_bird, lays_eggs],       builds_nest).
rule([is_bird, can_fly],         can_migrate).
rule([builds_nest, can_migrate], seasonal_nester).

all_known([]).
all_known([C|Cs]) :- known(C), all_known(Cs).

forward :-
    rule(Conditions, Conclusion),
    \+ known(Conclusion),
    all_known(Conditions), !,
    assertz(known(Conclusion)),
    format('Derived: ~w~n', [Conclusion]),
    forward.
forward.
