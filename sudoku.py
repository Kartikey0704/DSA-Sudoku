'''Sudoku Solver in Python
This code provides functions to solve and generate Sudoku puzzles using backtracking and randomization techniques.
Puzzle is hardcoded for demonstration purposes.
'''
import numpy as np

# Function to find an empty cell in the Sudoku board
def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return i, j  # row, col
    return None

# Function to check if placing a number is valid
def is_valid(board, num, pos):
    row, col = pos

    # Check row
    if num in board[row]:
        return False

    # Check column
    if num in board[:, col]:
        return False

    # Check 3x3 sub-grid
    box_x = col // 3
    box_y = row // 3
    if num in board[box_y*3:box_y*3+3, box_x*3:box_x*3+3]:
        return False

    return True

# Backtracking Sudoku solver
def solve_sudoku(board):
    empty = find_empty(board)
    if not empty:
        return True  # Solved
    row, col = empty

    for num in range(1, 10):
        if is_valid(board, num, (row, col)):
            board[row][col] = num
            if solve_sudoku(board):
                return True
            board[row][col] = 0  # Undo move

    return False

# Example Sudoku puzzle (0 represents empty cells)
puzzle = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

# Convert to NumPy array
board = np.array(puzzle)

print("Sudoku Puzzle:")
print(board)

if solve_sudoku(board):
    print("\nSolved Sudoku:")
    print(board)
else:
    print("\nNo solution exists.")
