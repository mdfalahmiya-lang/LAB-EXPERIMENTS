# Alpha-Beta Pruning for Gaming
# To get the same answer as minimax faster by pruning (skipping) branches that cannot change the final decision.

import math

def alphabeta(depth, node, is_max, scores, height, alpha, beta):
    global pruned
    if depth == height:
        return scores[node]
    if is_max:
        best = -math.inf
        for child in (node * 2, node * 2 + 1):
            best = max(best, alphabeta(depth + 1, child, False, scores, height, alpha, beta))
            alpha = max(alpha, best)
            if beta <= alpha:
                pruned += 1
                break
        return best
    best = math.inf
    for child in (node * 2, node * 2 + 1):
        best = min(best, alphabeta(depth + 1, child, True, scores, height, alpha, beta))
        beta = min(beta, best)
        if beta <= alpha:
            pruned += 1
            break
    return best

if __name__ == "__main__":
    pruned = 0

    scores = [3, 5, 2, 9, 12, 5, 23, 23]
    height = int(math.log2(len(scores)))
    print('Leaf values   :', scores)
    print('Optimal value (alpha-beta):', alphabeta(0, 0, True, scores, height, -math.inf, math.inf))
    print('Number of pruning cut-offs:', pruned)
