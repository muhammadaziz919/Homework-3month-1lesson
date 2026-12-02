# 8. A va B sonlari berilgan (float tipida). Ularning qaysi birida qo’ldiq qismi kichik

A = float(input("A = "))
B = float(input("B = "))

a = A % 1
b = B % 1

if a < b:
    print("A niki kichik")
elif b < a:
    print("B niki kichik")
else:
    print(" Teng")