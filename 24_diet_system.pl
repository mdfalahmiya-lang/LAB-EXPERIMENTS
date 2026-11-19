% Prolog Program for a Dieting System based on Disease
% To build a small rule-based system in Prolog that suggests a diet for a given disease (educational demo only).
% Run: swipl -s 24_diet_system.pl   (then type the queries at the ?- prompt)

diet(diabetes,     'Low sugar, high fibre: oats, vegetables, whole grains. Avoid sweets and sugary drinks.').
diet(hypertension, 'Low salt: fruits, vegetables, low-fat dairy. Avoid pickles and processed food.').
diet(anaemia,      'Iron-rich foods: spinach, beetroot, dates, pulses. Take vitamin C with meals.').
diet(obesity,      'Calorie-controlled: salads, fruits, lean protein. Avoid fried food and sugary snacks.').

suggest(Disease) :-
    diet(Disease, Plan),
    format('Disease : ~w~nDiet    : ~w~n', [Disease, Plan]), !.
suggest(Disease) :-
    format('No diet information available for ~w.~n', [Disease]).
