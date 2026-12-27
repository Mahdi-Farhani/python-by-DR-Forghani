"""میانگین سه عدد با تابع"""

def average(a, b, c):
    return (a + b + c) / 3


if __name__ == "__main__":
    a = float(input())
    b = float(input())
    c = float(input())
    print(average(a, b, c))
