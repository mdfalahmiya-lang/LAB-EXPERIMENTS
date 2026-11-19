% Prolog Program for Planets Database
% To store facts about the planets in Prolog and query them using rules.
% Run: swipl -s 20_planets_database.pl   (then type the queries at the ?- prompt)

% planet(Name, Position, Type, DistanceFromSun_in_million_km)
planet(mercury, 1, terrestrial,   57.9).
planet(venus,   2, terrestrial,  108.2).
planet(earth,   3, terrestrial,  149.6).
planet(mars,    4, terrestrial,  227.9).
planet(jupiter, 5, gas_giant,    778.5).
planet(saturn,  6, gas_giant,   1434.0).
planet(uranus,  7, ice_giant,   2871.0).
planet(neptune, 8, ice_giant,   4495.1).

inner(P) :- planet(P, N, _, _), N =< 4.
of_type(T, L) :- findall(P, planet(P, _, T, _), L).
farther(A, B) :-
    planet(A, _, _, DA),
    planet(B, _, _, DB),
    DA > DB.
