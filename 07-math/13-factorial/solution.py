"""فاکتوریل با math.factorial"""

import math

n = int(input())
if n < 0:
    print("Enter a non-negative integer.")
else:
    print(math.factorial(n))
