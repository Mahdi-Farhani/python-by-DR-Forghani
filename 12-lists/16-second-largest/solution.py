"""دومین عدد بزرگ بدون sort"""

numbers = list(map(int, input().split()))
largest = second = None
for number in numbers:
    if largest is None or number > largest:
        second, largest = largest, number
    elif number < largest and (second is None or number > second):
        second = number
print(second if second is not None else "No second distinct value.")
