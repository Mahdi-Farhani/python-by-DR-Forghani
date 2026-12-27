"""مقلوب ارقام عدد صحیح"""

original = int(input())
n = abs(original)
reverse = 0
while n > 0:
    reverse = reverse * 10 + n % 10
    n //= 10
if original < 0:
    reverse = -reverse
print(reverse)
