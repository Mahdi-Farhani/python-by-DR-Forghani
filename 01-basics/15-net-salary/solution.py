"""حقوق خالص پس از مالیات و بیمه"""

salary = float(input())
tax = salary * 0.10
insurance = salary * 0.07
print(f"{salary - tax - insurance:.2f}")
