"""مجموع هر سطر و هر ستون ماتریس"""

def read_matrix(rows, cols):
    if rows < 1 or cols < 1:
        raise ValueError("Matrix dimensions must be positive.")
    matrix = []
    for _ in range(rows):
        row = list(map(int, input().split()))
        if len(row) != cols:
            raise ValueError("Incorrect row length.")
        matrix.append(row)
    return matrix


try:
    rows, cols = map(int, input().split())
    matrix = read_matrix(rows, cols)
except (ValueError, EOFError):
    print("Invalid matrix input.")
else:
    print("Rows:", [sum(row) for row in matrix])
    print("Columns:", [sum(column) for column in zip(*matrix)])
