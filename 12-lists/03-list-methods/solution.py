"""متدهای مدیریت لیست"""

animals = ["cat", "cat", "dog"]
snapshot = animals.copy()
animals.append("fox")
print(animals)
print(snapshot)
print(animals.count("cat"))
print(animals.index("dog"))
animals.insert(1, "owl")
print(animals)
print(animals.pop(2))
animals.remove("cat")
print(animals)
animals.reverse()
print(animals)
animals.clear()
print(animals)
