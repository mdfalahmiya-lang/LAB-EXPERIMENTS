# Minimax Algorithm for Gaming
# To find the best achievable value in a two-player game by assuming both players play optimally.

import math

def minimax(depth, node, is_max, scores, height):
    if depth == height:
        return scores[node]
    left = minimax(depth + 1, node * 2, not is_max, scores, height)
    right = minimax(depth + 1, node * 2 + 1, not is_max, scores, height)
    return max(left, right) if is_max else min(left, right)

if __name__ == "__main__":
    scores = [3, 5, 2, 9, 12, 5, 23, 23]
    height = int(math.log2(len(scores)))
    print('Leaf values   :', scores)
    print('Tree height   :', height)
    print('Optimal value for MAX player:', minimax(0, 0, True, scores, height))
