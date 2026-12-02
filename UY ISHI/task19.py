# 19. Uch xonalik son berilgan. Uning raqamlari bir xil emasligni aniglang.


A = int(input("A = "))

yuzlar = A // 100
onlar = (A // 10) % 10
birlar = A % 10

if yuzlar != onlar and onlar != birlar and yuzlar != birlar:
    print("Barcha raqamlar har xil")
else:
    print("Raqamlar bir xil yoki ayrimlari teng")