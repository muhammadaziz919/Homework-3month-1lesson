# // ## 7. 2 xonali sonni teskari qilish

# // ### 📝 Shart

# // 2 xonali son berilgan.

# // Raqamlar o‘rni almashtirilib chiqarilsin

son = int(input("2 xonali son kiriting: "))

onlar = son // 10
birlar = son % 10

teskari = birlar * 10 + onlar

print("Teskari son:", teskari)