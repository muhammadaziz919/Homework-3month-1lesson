# 21. Uch xonalik son berilgan. Uning raqamlari o’sish yoki kamayish tartibidami

# aniqlang.

A = int(input("A = "))

yuzlar = A // 100
onlar = (A // 10) % 10
birlar = A % 10

if yuzlar < onlar < birlar:
    print("O'sish tartibida")
elif yuzlar > onlar > birlar:
    print("Kamayish tartibida")
else:
    print("Tartibda joylashmagan")