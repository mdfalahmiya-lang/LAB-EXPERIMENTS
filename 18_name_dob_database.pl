% Prolog Program for a Database with Name and DOB
% To create a Prolog database of people with their date of birth and answer queries on it.
% Run: swipl -s 18_name_dob_database.pl   (then type the queries at the ?- prompt)

% person(Name, date(Day, Month, Year))
person(ravi,  date(12, 5, 2005)).
person(priya, date(3, 11, 2004)).
person(arun,  date(25, 8, 2005)).
person(meena, date(30, 1, 2004)).

dob(Name, D/M/Y) :- person(Name, date(D, M, Y)).
born_in(Year, Names) :- findall(N, person(N, date(_, _, Year)), Names).
older(A, B) :-
    person(A, date(_, _, YA)),
    person(B, date(_, _, YB)),
    YA < YB.
