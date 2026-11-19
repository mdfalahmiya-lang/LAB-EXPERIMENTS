# Genetic Algorithm for Optimizing a Mathematical Function
# To find the maximum of f(x) = -x^2 + 10x + 20 using a genetic algorithm.

import random

if __name__ == "__main__":
    random.seed(42)
    BITS, POP, GENS = 10, 20, 30
    f = lambda x: -x**2 + 10*x + 20            # maximum at x = 5, f(5) = 45
    decode = lambda c: int(''.join(map(str, c)), 2) * 10 / (2**BITS - 1)   # map to [0, 10]
    fitness = lambda c: f(decode(c))

    pop = [[random.randint(0, 1) for _ in range(BITS)] for _ in range(POP)]
    for g in range(GENS + 1):
        pop.sort(key=fitness, reverse=True)
        if g % 5 == 0:
            print(f'Generation {g:2d}: best x = {decode(pop[0]):.4f}, f(x) = {fitness(pop[0]):.4f}')
        parents = pop[:POP // 2]                                 # selection
        children = []
        while len(children) < POP - len(parents):
            a, b = random.sample(parents, 2)
            cut = random.randint(1, BITS - 1)                    # crossover
            child = a[:cut] + b[cut:]
            if random.random() < 0.2:                            # mutation
                i = random.randrange(BITS); child[i] ^= 1
            children.append(child)
        pop = parents + children

    best = max(pop, key=fitness)
    print("\nBest solution: x =", round(decode(best), 4), " f(x) =", round(fitness(best), 4))
