"""دسته‌بندی نمرات به عالی، قبول و مردود"""

try:
    grades = list(map(float, input().split()))
    if any(not 0 <= grade <= 20 for grade in grades):
        raise ValueError
except ValueError:
    print("Grades must be numbers from 0 to 20.")
else:
    excellent, passing, failing = [], [], []
    for grade in grades:
        if grade >= 18:
            excellent.append(grade)
        elif grade >= 10:
            passing.append(grade)
        else:
            failing.append(grade)
    print(f"Excellent: {excellent}")
    print(f"Pass: {passing}")
    print(f"Fail: {failing}")
