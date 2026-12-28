"""حذف نام‌های تکراری با حفظ ترتیب"""

seen = set()
unique = []
for item in input().split(","):
    name = item.strip()
    if name and name not in seen:
        seen.add(name)
        unique.append(name)
print(unique)
