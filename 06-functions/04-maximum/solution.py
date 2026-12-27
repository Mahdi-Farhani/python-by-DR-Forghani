"""بیشینهٔ دو عدد با تابع شرطی"""

def maximum(a, b):
    if a >= b:
        return a
    return b


if __name__ == "__main__":
    print(maximum(int(input()), int(input())))
