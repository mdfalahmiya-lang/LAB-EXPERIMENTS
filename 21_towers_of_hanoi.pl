% Prolog Program for Towers of Hanoi
% To solve the Towers of Hanoi puzzle for n disks using recursion in Prolog.
% Run: swipl -s 21_towers_of_hanoi.pl   (then type the queries at the ?- prompt)

hanoi(0, _, _, _) :- !.
hanoi(N, From, To, Via) :-
    N1 is N - 1,
    hanoi(N1, From, Via, To),
    format('Move disk ~w from ~w to ~w~n', [N, From, To]),
    hanoi(N1, Via, To, From).
