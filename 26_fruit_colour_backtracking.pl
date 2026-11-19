% Prolog Program for Fruit and its Colour using Backtracking
% To list fruits and their colours using backtracking in Prolog.
% Run: swipl -s 26_fruit_colour_backtracking.pl   (then type the queries at the ?- prompt)

fruit_color(apple,      red).
fruit_color(banana,     yellow).
fruit_color(grapes,     green).
fruit_color(orange,     orange).
fruit_color(cherry,     red).
fruit_color(lemon,      yellow).
fruit_color(lime,       green).
fruit_color(strawberry, red).

show_all :-
    fruit_color(F, C),
    format('~w is ~w~n', [F, C]),
    fail.
show_all.

show_color(Color) :-
    fruit_color(F, Color),
    format('~w~n', [F]),
    fail.
show_color(_).
