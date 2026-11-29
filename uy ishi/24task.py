x = int(input("X = "))
y = int(input("Y = "))

if x < 1 or x > 8 or y < 1 or y > 8:
    print("X va Y 1 dan 8 gacha bo'lishi kerak")
elif (x + y) % 2 == 0:
    print("Qora katak")
else:
    print("Oq katak")