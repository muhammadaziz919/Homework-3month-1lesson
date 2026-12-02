# 20. -999 dan 999 oraligida son berilgan. Uni musbat yoki manfiyligni va nechi xonaligini

A = int(input("A = "))

if A > 0:
    print("Musbat son")
elif A < 0:
    print("Manfiy son")
else:
    print("Nol")

if abs(A) < 10:
    print("1 xonali")
elif abs(A) < 100:
    print("2 xonali")
else:
    print("3 xonali")