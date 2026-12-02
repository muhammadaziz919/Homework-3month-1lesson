# 22. To’rt xonalik son berilgan. Uning raqamlari chapga ham o’ngga ham bir xil o’qilishini aniqlang.

A = int(input("A = "))

minglar = A // 1000
yuzlar = (A // 100) % 10
onlar = (A // 10) % 10
birlar = A % 10

if minglar == birlar and yuzlar == onlar:
    print("Palindrom son")
else:
    print("Palindrom son emas")