"""حذف عضو و مدیریت مقدار ناموجود"""

names = ["Ali", "Sara", "Nima", "Sara"]
if "Sara" in names:
    names.remove("Sara")
print(names)
if "Reza" in names:
    names.remove("Reza")
else:
    print("Not Found")
