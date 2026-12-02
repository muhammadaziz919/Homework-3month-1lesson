# ## 6. 3 xonali son raqamlarini ajratish

# ### 📝 Shart

# 3 xonali son berilgan.

# Uning yuzlar, o‘nlar va birlar xonasidagi raqamlarni chiqaring.



son = int(input("3 xonali raqam kiriting: "))

yuzlar = son // 100
onlar = (son // 10) % 10
birlar = son % 10

print("Yuzlik son:", yuzlar)
print("O'nlik son:", onlar)
print("Birlik son:", birlar)