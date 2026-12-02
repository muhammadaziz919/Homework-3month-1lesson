# ## 16. Xizmat haqqi hisoblash

# ### 📝 Shart

# Ovqat narxi va xizmat foizi beriladi.

# Xizmat haqqi va umumiy summani chiqaring.


cost_meal = int(input())
prcwork = int(input())

costofwork = cost_meal * prcwork / 100
umumiy_summa = cost_meal + costofwork

print(f"Xizmat haqqi {costofwork:g} so'm")
print(f"Hammasi {umumiy_summa:g} so'm bo'ladi")