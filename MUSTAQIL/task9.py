# ## 9. A, B, C qiymatlarini almashtirish

# ### 📝 Shart

# A, B va C sonlari berilgan.

# A → B, B → C, C → A ko‘rinishida almashtiring.



A = int(input("A = "))
B = int(input("B = "))
C = int(input("C = "))

temp = A
A = C
C = B
B = temp

print ("\n=================\n")

print("A =", A)
print("B =", B)
print("C =", C)