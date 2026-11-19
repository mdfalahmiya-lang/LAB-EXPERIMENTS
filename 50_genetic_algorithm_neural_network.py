# Genetic Algorithm to Evolve a Neural Network
# To evolve the weights of a neural network with a genetic algorithm (no backpropagation) to solve XOR.

import numpy as np

def forward(g, X):
    W1, b1, W2, b2 = g[:6].reshape(2, 3), g[6:9], g[9:12].reshape(3, 1), g[12]
    return tanh_sig(np.tanh(X @ W1 + b1) @ W2 + b2).ravel()

if __name__ == "__main__":
    rng = np.random.RandomState(5)
    X = np.array([[0,0],[0,1],[1,0],[1,1]], float); y = np.array([0,1,1,0], float)
    SHAPE = (2, 3, 1); N_GENES = 2*3 + 3 + 3*1 + 1                    # 2-3-1 network: 13 weights
    tanh_sig = lambda z: 1 / (1 + np.exp(-z))


    fitness = lambda g: -np.mean((forward(g, X) - y) ** 2)
    pop = rng.randn(40, N_GENES) * 2

    for gen in range(201):
        fit = np.array([fitness(g) for g in pop])
        order = np.argsort(-fit); pop, fit = pop[order], fit[order]
        if gen % 40 == 0:
            print(f'Generation {gen:3d}: best MSE = {-fit[0]:.5f}')
        elite = pop[:10]
        kids = []
        while len(kids) < 30:
            a, b = elite[rng.randint(10)], elite[rng.randint(10)]
            mask = rng.rand(N_GENES) < 0.5                            # uniform crossover
            child = np.where(mask, a, b) + rng.randn(N_GENES) * 0.3 * (rng.rand(N_GENES) < 0.3)   # mutation
            kids.append(child)
        pop = np.vstack([elite, kids])

    best = pop[0]
    print("\nInput -> Output -> Class")
    for xi, p in zip(X, forward(best, X)):
        print(xi.astype(int), '->', round(float(p), 4), '->', int(p > 0.5))
