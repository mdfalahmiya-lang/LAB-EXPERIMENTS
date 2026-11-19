# Bayesian Network for Probabilistic Relationships
# To model probabilistic relationships between variables with a Bayesian network and answer queries.

from itertools import product

def joint(r, s, w):
    pw = P_W[(s, r)] if w else 1 - P_W[(s, r)]
    return P_R[r] * P_S[r][s] * pw

def query_rain_given_wet():
    num = sum(joint(True, s, True) for s in (True, False))
    den = sum(joint(r, s, True) for r, s in product((True, False), repeat=2))
    return num / den

if __name__ == "__main__":
    # Bayesian network: Rain -> Sprinkler, Rain -> WetGrass, Sprinkler -> WetGrass
    P_R = {True: 0.2, False: 0.8}
    P_S = {True: {True: 0.01, False: 0.99}, False: {True: 0.4, False: 0.6}}          # P(S | R)
    P_W = {(True, True): 0.99, (True, False): 0.8, (False, True): 0.9, (False, False): 0.0}  # P(W=T | S, R)



    print('P(WetGrass = True)           =', round(sum(joint(r, s, True) for r, s in product((True, False), repeat=2)), 4))
    print('P(Rain = True | Wet = True)  =', round(query_rain_given_wet(), 4))
    num = sum(joint(r, True, True) for r in (True, False))
    den = sum(joint(r, s, True) for r, s in product((True, False), repeat=2))
    print('P(Sprinkler = True | Wet = True) =', round(num / den, 4))
