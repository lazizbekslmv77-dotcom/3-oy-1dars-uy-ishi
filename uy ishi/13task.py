a = int(input("A = "))
tub = True
if a < 2:
    tub = False
i = 2
while i * i <= a and tub:
    if a % i == 0:
        tub = False
    i = i + 1
if tub:
    print(a, "tub son")
else:
    print(a, "tub son emas")