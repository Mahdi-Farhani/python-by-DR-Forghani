"""برد پرتاب در مدل سادهٔ فیزیک"""

import math

speed = 50
angle = math.radians(45)
gravity = 9.81
distance = speed ** 2 * math.sin(2 * angle) / gravity
print(f"{distance:.2f}")
