# Markov Chain Model for Predicting Sequences
# To model a sequence of events (weather) with a Markov chain and predict future states.

import numpy as np

def simulate(start, days):
    seq, s = [start], states.index(start)
    for _ in range(days):
        s = np.random.choice(3, p=P[s]); seq.append(states[s])
    return seq

if __name__ == "__main__":
    np.random.seed(3)
    states = ['Sunny', 'Cloudy', 'Rainy']
    P = np.array([[0.7, 0.2, 0.1],
                  [0.3, 0.4, 0.3],
                  [0.2, 0.3, 0.5]])                    # transition matrix (rows sum to 1)


    print("Transition matrix:\n", P)
    print("\nPredicted 10-day sequence starting Sunny:\n", ' -> '.join(simulate('Sunny', 10)))
    print("\nTwo-step probabilities (P^2):\n", np.linalg.matrix_power(P, 2).round(3))
    vals, vecs = np.linalg.eig(P.T)
    pi = np.real(vecs[:, np.argmax(np.real(vals))]); pi /= pi.sum()
    print("\nLong-run (stationary) distribution:")
    for s, p in zip(states, pi): print(f'  {s:7}: {p:.4f}')
