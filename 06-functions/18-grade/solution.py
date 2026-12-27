"""درجه‌بندی نمره با تابع"""

def letter_grade(grade):
    if not 0 <= grade <= 20:
        return "Invalid grade."
    if grade >= 18:
        return "A"
    if grade >= 14:
        return "B"
    if grade >= 10:
        return "C"
    return "D"


if __name__ == "__main__":
    print(letter_grade(float(input())))
