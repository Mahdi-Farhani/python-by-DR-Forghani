"""ادغام و مرتب‌سازی دو فهرست"""

first = list(map(int, input().split()))
second = list(map(int, input().split()))
print(sorted(first + second))
