# Tic Tac Toe Game
# To implement the Tic Tac Toe game in which a human plays against a computer that never makes a losing move.

import sys

def show(b):
    for i in range(0, 9, 3):
        print(' ' + ' | '.join(b[i:i+3]))
        if i < 6: print('---+---+---')
    print()

def winner(b):
    for a, c, d in LINES:
        if b[a] != ' ' and b[a] == b[c] == b[d]:
            return b[a]
    return 'Draw' if ' ' not in b else None

def minimax(b, player):
    w = winner(b)
    if w == 'O': return 1
    if w == 'X': return -1
    if w == 'Draw': return 0
    scores = []
    for i in range(9):
        if b[i] == ' ':
            b[i] = player
            scores.append(minimax(b, 'X' if player == 'O' else 'O'))
            b[i] = ' '
    return max(scores) if player == 'O' else min(scores)

def best_move(b):
    best, move = -2, None
    for i in range(9):
        if b[i] == ' ':
            b[i] = 'O'
            s = minimax(b, 'X')
            b[i] = ' '
            if s > best: best, move = s, i
    return move

if __name__ == "__main__":
    LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]





    board = [' '] * 9
    show(board)
    while not winner(board):
        pos = int(input('Your move (1-9): ')) - 1
        print('You chose', pos + 1)
        if board[pos] != ' ':
            print('Cell already taken, try again.')
            continue
        board[pos] = 'X'
        if winner(board):
            show(board)
            break
        board[best_move(board)] = 'O'
        show(board)
    r = winner(board)
    print("Result:", "It's a draw!" if r == 'Draw' else f"{r} wins!")
