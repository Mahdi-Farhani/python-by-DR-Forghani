"""شمارش حروف صدادار انگلیسی"""

text = input()
print(sum(char in "aeiouAEIOU" for char in text))
