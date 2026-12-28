"""جست‌وجوی مقدار در ماتریس و گزارش مختصات"""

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
    target = int(input())
except (ValueError, EOFError):
    print("Invalid matrix or target.")
else:
    matches = []
    for i, row in enumerate(matrix):
        for j, value in enumerate(row):
            if value == target:
                matches.append((i, j))
    print(matches)
