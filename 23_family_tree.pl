% Prolog Program for Family Tree
% To represent a family tree in Prolog and derive relationships such as father, mother, grandparent, sibling, uncle and aunt.
% Run: swipl -s 23_family_tree.pl   (then type the queries at the ?- prompt)

male(rajan).   male(kumar).   male(arun).   male(vishnu).
female(lakshmi). female(meena). female(priya). female(divya).

% parent(Parent, Child)
parent(rajan,   kumar).
parent(lakshmi, kumar).
parent(rajan,   meena).
parent(lakshmi, meena).
parent(kumar,   arun).
parent(priya,   arun).
parent(kumar,   divya).
parent(priya,   divya).
parent(meena,   vishnu).

father(F, C)      :- parent(F, C), male(F).
mother(M, C)      :- parent(M, C), female(M).
grandparent(G, C) :- parent(G, P), parent(P, C).
sibling(A, B)     :- parent(P, A), parent(P, B), A \= B.
uncle(U, N)       :- parent(P, N), sibling(U, P), male(U).
aunt(A, N)        :- parent(P, N), sibling(A, P), female(A).
