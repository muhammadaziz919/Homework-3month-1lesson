# ## 21. Parallelepiped yuzasi

# ### 📝 Shart

# a, b, c tomonlari berilgan.

# Yuzasini toping.

# ### 📌 Formula

# S=2(ab+bc+ac)



a = int(input("a = "))
b = int(input("b = "))
c = int(input("c = "))

S = 2 * (a*b + b*c + a*c)

print(S)