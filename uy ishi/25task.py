x1 = int(input("X1 = "))
y1 = int(input("Y1 = "))
x2 = int(input("X2 = "))
y2 = int(input("Y2 = "))

if x1 < 1 or x1 > 8 or y1 < 1 or y1 > 8 or x2 < 1 or x2 > 8 or y2 < 1 or y2 > 8:
    print("Hamma koordinatalar 1 dan 8 gacha bo'lishi kerak")
elif (x1 + y1) % 2 == (x2 + y2) % 2:
    print("Ha, ikkala katak bir xil rangda")
else:
    print("Yo'q, kataklar turli rangda")