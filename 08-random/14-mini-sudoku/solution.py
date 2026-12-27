"""پروژهٔ سودوکوی سادهٔ ۴×۴"""

import random

# دو خانهٔ خالی در هر ردیف؛ الگوی سرنخ‌ها از پیش تعیین شده است.
base = [[1, 2, 3, 4], [3, 4, 1, 2], [2, 1, 4, 3], [4, 3, 2, 1]]
digits = random.sample([1, 2, 3, 4], 4)
solution = [[digits[n - 1] for n in row] for row in base]
givens = {(0, 0), (0, 3), (1, 1), (1, 2), (2, 1), (2, 2), (3, 0), (3, 3)}
board = [[solution[r][c] if (r, c) in givens else 0 for c in range(4)] for r in range(4)]


def show(grid):
    for row in grid:
        print(" ".join(str(n) if n else "." for n in row))


def solved(grid):
    digits = {1, 2, 3, 4}
    for i in range(4):
        if set(grid[i]) != digits or {grid[r][i] for r in range(4)} != digits:
            return False
    for r in (0, 2):
        for c in (0, 2):
            if {grid[i][j] for i in range(r, r + 2) for j in range(c, c + 2)} != digits:
                return False
    return True


print("Enter row column value (1-4); 0 clears; ? shows solution; q quits.")
while True:
    show(board)
    if solved(board):
        print("Solved!")
        break
    try:
        move = input().strip().lower()
    except EOFError:
        break
    if move == "q":
        break
    if move == "?":
        print("Solution:")
        show(solution)
        continue
    try:
        row, col, value = map(int, move.split())
    except ValueError:
        print("Enter three integers.")
        continue
    if not (1 <= row <= 4 and 1 <= col <= 4 and 0 <= value <= 4):
        print("Invalid move.")
        continue
    row -= 1
    col -= 1
    if (row, col) in givens:
        print("Fixed cell.")
    else:
        board[row][col] = value
