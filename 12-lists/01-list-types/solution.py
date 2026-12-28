"""انواع لیست و عملیات پایه"""

empty = []
numbers = [1, 2, 3, 4]
letters = ["a", "b", "c"]
mixed = [1, "Python", 3.14]
matrix = [[1, 2], [3, 4]]
for values in (empty, numbers, letters, mixed, matrix):
    print(values)
print(numbers[0])
print(numbers[-1])
print(numbers[1:4])
