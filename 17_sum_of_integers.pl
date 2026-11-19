% Prolog Program to Sum the Integers from 1 to n
% To write a Prolog program that finds the sum of the integers from 1 to n using recursion.
% Run: swipl -s 17_sum_of_integers.pl   (then type the queries at the ?- prompt)

% sum of the integers 1..N
sum(0, 0) :- !.
sum(N, S) :-
    N > 0,
    N1 is N - 1,
    sum(N1, S1),
    S is S1 + N.
