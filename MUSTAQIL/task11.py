# ## 11. Kunlarni soat, daqiqa, soniyaga aylantirish

# ### 📝 Shart

# Kunlar soni beriladi.

# Uni soat, daqiqa va soniyaga aylantiring.


day = int(input("Kunlar soni: "))

h = day * 24
m = h * 60
s = m * 60

print(f"{day} kun {h} soatga teng")
print(f"{day} kun {m} daqiqaga teng")
print(f"{day} kun {s} soniyaga teng")