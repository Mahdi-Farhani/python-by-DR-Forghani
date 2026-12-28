"""مرور مثال‌های کاربردی لیست"""

nums = [10, 20, 30, 40]
print(nums)
print(nums[1])
nums.append(50)
print(nums)
nums.remove(20)
print(nums)
nums[0] = 100
print(nums)
nums.sort()
print(nums)
print(30 in nums)
print(len(nums))
print(sum(nums) / len(nums))
fruits = ["Apple", "Banana"]
print(fruits)
print(fruits[0:2])
matrix = [[1, 2], [3, 4]]
print(matrix)
print(matrix[0][1])
print(",".join(fruits))
unique = list(set(nums + [nums[0]]))
print(set(unique) == set(nums) and len(unique) == len(nums))
