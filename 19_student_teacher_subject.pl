% Prolog Program for Student-Teacher-Subject-Code
% To relate students, teachers, subjects and subject codes using Prolog facts and rules.
% Run: swipl -s 19_student_teacher_subject.pl   (then type the queries at the ?- prompt)

% student(Name, Subject).   teacher(Name, Subject).   subject(Subject, Code).
student(arun,  ai).
student(priya, os).
student(ravi,  ai).
student(meena, dbms).

teacher(dr_kumar, ai).
teacher(dr_devi,  os).
teacher(dr_raja,  dbms).

subject(ai,   csa17).
subject(os,   csa0405).
subject(dbms, csa10).

teaches(T, S) :- teacher(T, Sub), student(S, Sub).
code_of(Student, Code) :- student(Student, Sub), subject(Sub, Code).
