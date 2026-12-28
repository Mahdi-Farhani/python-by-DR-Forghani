"""گزارش مشخصات دانشجو با f-string"""

name = input().strip()
student_id = input().strip()
grade = float(input())
print(f"Student report\nName: {name}\nStudent ID: {student_id}\nGrade: {grade:.2f}")
