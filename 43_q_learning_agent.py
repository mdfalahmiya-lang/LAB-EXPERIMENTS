# Reinforcement Learning Agent for a Basic Environment
# To train a reinforcement learning agent using Q-learning to reach a goal in a 4x4 grid world.

import numpy as np

def step(s, a):
    r, c = s[0] + ACTIONS[a][0], s[1] + ACTIONS[a][1]
    if not (0 <= r < N and 0 <= c < N):
        r, c = s
    ns = (r, c)
    if ns == GOAL: return ns, 10, True
    if ns == PIT:  return ns, -10, True
    return ns, -1, False

if __name__ == "__main__":
    np.random.seed(0)
    N = 4                                   # 4x4 grid world, start (0,0), goal (3,3), pit (1,3)
    GOAL, PIT = (3, 3), (1, 3)
    ACTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]           # up, down, left, right
    ARROWS = ['^', 'v', '<', '>']
    Q = np.zeros((N, N, 4))
    alpha, gamma, eps = 0.1, 0.9, 0.2


    for episode in range(3000):
        s, done = (0, 0), False
        while not done:
            a = np.random.randint(4) if np.random.rand() < eps else int(np.argmax(Q[s]))
            ns, r, done = step(s, a)
            Q[s][a] += alpha * (r + gamma * np.max(Q[ns]) - Q[s][a])
            s = ns

    print('Learned policy (G = goal, X = pit):')
    for r in range(N):
        row = ''
        for c in range(N):
            row += ' G ' if (r, c) == GOAL else ' X ' if (r, c) == PIT else f' {ARROWS[int(np.argmax(Q[r, c]))]} '
        print(row)
    s, path, done = (0, 0), [(0, 0)], False
    while not done and len(path) < 20:
        s, _, done = step(s, int(np.argmax(Q[s]))); path.append(s)
    print("\nPath from start:", path)
