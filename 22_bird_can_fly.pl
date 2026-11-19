% Prolog Program to Check whether a Bird can Fly
% To decide whether a given bird can fly using facts, rules and negation as failure in Prolog.
% Run: swipl -s 22_bird_can_fly.pl   (then type the queries at the ?- prompt)

bird(sparrow).
bird(eagle).
bird(parrot).
bird(penguin).
bird(ostrich).

cannot_fly(penguin).
cannot_fly(ostrich).

can_fly(X) :- bird(X), \+ cannot_fly(X).

fly_status(X) :- can_fly(X), format('~w can fly.~n', [X]), !.
fly_status(X) :- bird(X), format('~w cannot fly.~n', [X]), !.
fly_status(X) :- format('~w is not a known bird.~n', [X]).
