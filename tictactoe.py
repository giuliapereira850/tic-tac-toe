"""
Tic Tac Toe Player
"""

import math
from copy import deepcopy

X = "X"
O = "O"
EMPTY = None

"""
Returns starting state of the board.
"""
def initial_state():
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]

"""
Returns player who has the next turn on a board.
"""
def player(board):
    # Algorithm with O(1) space and O(n) time
    xs = 0
    os = 0
    for row in board:
        xs += row.count(X)
        os += row.count(O)

    # Algorithm with O(1) space and O(2n) time, but better readability
    # xs = sum(row.count(X) for row in board)
    # os = sum(row.count(O) for row in board)

    if xs > os:
        return O # X made their turn
    else:
        return X # Either it's the start of the game or O made their turn

"""
Returns set of all possible actions (i, j) available on the board.
"""
def actions(board):
    empty_spaces = set()
    for i, row in enumerate(board):
        for j, col in enumerate(row):
            if col == EMPTY:
                empty_spaces.add((i, j))
    return empty_spaces

"""
Returns the board that results from making move (i, j) on the board.
"""
def result(board, action):
    i, j = action
    boundary = range(len(board))
    if i in boundary and j in boundary and board[i][j] == EMPTY:
        next_player = player(board)
        new_board = deepcopy(board)
        new_board[i][j] = next_player
        return new_board
    else:
        raise Exception("Invalid move")

"""
Returns the winner of the game, if there is one.
"""
def winner(board):
    diagonal1 = []
    for i, row in enumerate(board):
        # Check for horizontal wins
        if row == [X, X, X]:
            return X
        elif row == [O, O, O]:
            return O

        col = []
        for j, elem in enumerate(row):
            col.append(board[j][i]) # For every row, take note of their equivalent column
            if i == j:
                diagonal1.append(elem) # Take note of one of the diagonals too to save time

        # Check for vertical wins
        if col == [X, X, X]:
            return X
        elif col == [O, O, O]:
            return O

    # Check for diagonal wins
    diagonal2 = [board[0][2], board[1][1], board[2][0]]
    if diagonal1 == [X, X, X] or diagonal2 == [X, X, X]:
        return X
    elif diagonal1 == [O, O, O] or diagonal2 == [O, O, O]:
        return O
    else:
        return None

"""
Returns True if game is over, False otherwise.
"""
def terminal(board):
    if winner(board) is not None:
        return True
    # If there are no empty spaces, it's a tie
    for row in board:
        for col in row:
            if col == EMPTY:
                return False
    return True

"""
Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
"""
def utility(board):
    winner_player = winner(board)
    if winner_player == X:
        return 1
    elif winner_player == O:
        return -1
    return 0

"""
Returns the optimal action for the current player on the board.
"""
def minimax(board):
    score_action = minimax_pair(board)
    return score_action[1]

def minimax_pair(board):
    if terminal(board):
        return utility(board), None

    action_set = list(actions(board))
    score_set = []
    for action in action_set:
        new_board = result(board, action)
        score = utility(new_board)
        if score == 0:
            next_minimax = minimax_pair(new_board)
            score = next_minimax[0]
        score_set.append(score)

    next_player = player(board)
    if next_player == X:
        best_score = max(score for score in score_set)
    else:
        best_score = min(score for score in score_set)

    i = score_set.index(best_score)
    return best_score, action_set[i]