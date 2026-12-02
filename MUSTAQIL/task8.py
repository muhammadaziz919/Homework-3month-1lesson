# ## 8. 3 xonali sonni teskari yozish

# ### 📝 Shart

# 3 xonali son berilgan.

# Uni teskari tartibda chiqaring.


son = int(input("3 xonali son kiriting: "))
yuzlar = son // 100
onlar = (son // 10) % 10
birlar = son % 10

teskari = birlar * 100 + onlar * 10 + yuzlar

print("Teskari son:", teskari)