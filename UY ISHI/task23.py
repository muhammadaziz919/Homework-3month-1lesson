# 23. X va Y sonlari berilgan. Bu sonlar koordinata o’qining qaysi chorakgida ekanligni aniqlang.

x = int(input("X = "))
y = int(input("Y = "))

if x > 0 and y > 0:
    print("1-chorak")
elif x < 0 and y > 0:
    print("2-chorak")
elif x < 0 and y < 0:
    print("3-chorak")
elif x > 0 and y < 0:
    print("4-chorak")
else:
    print("Nuqta koordinata o'qida joylashgan")

