"""قدر مطلق با تابع"""

def absolute(n):
    if n < 0:
        return -n
    return n


if __name__ == "__main__":
    print(absolute(int(input())))
