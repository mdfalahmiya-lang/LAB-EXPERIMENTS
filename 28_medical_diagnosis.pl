% Prolog Program for Medical Diagnosis
% To build a simple rule-based diagnosis system that matches a patient's symptoms to diseases (educational demo only).
% Run: swipl -s 28_medical_diagnosis.pl   (then type the queries at the ?- prompt)

symptom(john, fever).   symptom(john, cough).
symptom(john, headache). symptom(john, body_pain).
symptom(mary, sneezing). symptom(mary, runny_nose). symptom(mary, itchy_eyes).
symptom(kevin, fever).  symptom(kevin, chills).
symptom(kevin, sweating). symptom(kevin, headache).

disease(flu,     [fever, cough, body_pain]).
disease(cold,    [sneezing, runny_nose]).
disease(allergy, [itchy_eyes, rash]).
disease(malaria, [fever, chills, sweating]).

has_all(_, []).
has_all(P, [S|Ss]) :- symptom(P, S), has_all(P, Ss).

diagnose(P, D) :- disease(D, Symptoms), has_all(P, Symptoms).

report(P) :-
    findall(D, diagnose(P, D), Ds),
    (   Ds = []
    ->  format('~w: no matching disease found. Consult a doctor.~n', [P])
    ;   format('~w may have: ~w~n', [P, Ds])
    ).
