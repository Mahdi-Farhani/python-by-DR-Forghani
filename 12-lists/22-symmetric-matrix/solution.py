"""تشخیص تقارن ماتریس مربعی"""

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
    size = int(input())
    matrix = read_matrix(size, size)
except (ValueError, EOFError):
    print("Invalid square matrix input.")
else:
    symmetric = all(
        matrix[i][j] == matrix[j][i]
        for i in range(size)
        for j in range(i + 1, size)
    )
    print(symmetric)
