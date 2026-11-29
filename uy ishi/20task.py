a = int(input("A (-999 dan 999 gacha) = "))

if a < -999 or a > 999:
    print("Son -999 dan 999 gacha bo'lishi kerak")
else:
    if a > 0:
        ishora = "musbat"
    elif a < 0:
        ishora = "manfiy"
    else:
        ishora = "nol"

    n = abs(a)
    if n < 10:
        xona = 1
    elif n < 100:
        xona = 2
    else:
        xona = 3

    print("Son", ishora, "va", xona, "xonali")