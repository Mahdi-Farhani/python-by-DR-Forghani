"""ساخت آرایهٔ عددی با array و معرفی NumPy"""

from array import array

values = array("i", [1, 2, 3])
print(type(values).__name__)
print(values.tolist())
