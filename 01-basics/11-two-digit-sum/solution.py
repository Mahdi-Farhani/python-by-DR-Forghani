"""جمع رقم یکان و دهگان"""

n = abs(int(input()))
ones = n % 10
tens = n // 10
print(tens + ones)
