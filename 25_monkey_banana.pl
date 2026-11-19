% Prolog Program for Monkey Banana Problem
% To solve the Monkey and Banana problem by searching through states in Prolog.
% Run: swipl -s 25_monkey_banana.pl   (then type the queries at the ?- prompt)

% state(MonkeyAt, MonkeyOn, BoxAt, HasBanana); the banana hangs in the middle of the room
pos(door).
pos(window).
pos(middle).

move(state(middle, on_box, middle, no), grab,
     state(middle, on_box, middle, yes)).
move(state(P, on_floor, P, H), climb,
     state(P, on_box, P, H)).
move(state(P1, on_floor, P1, H), push(P1, P2),
     state(P2, on_floor, P2, H)) :- pos(P2), P1 \= P2.
move(state(P1, on_floor, B, H), walk(P1, P2),
     state(P2, on_floor, B, H)) :- pos(P2), P1 \= P2.

solve(state(_, _, _, yes), []).
solve(S1, [Action|Rest]) :- move(S1, Action, S2), solve(S2, Rest).

% try plans of length 0, 1, 2, ... so the shortest plan is found first
plan(Start, Plan) :- length(Plan, _), solve(Start, Plan), !.

run :-
    plan(state(door, on_floor, window, no), Plan),
    forall(nth1(I, Plan, A), format('Step ~w: ~w~n', [I, A])).
