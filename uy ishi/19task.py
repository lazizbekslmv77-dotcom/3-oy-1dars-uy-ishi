a = int(input(" 3 xonsli son kiritng"))
b = a % 10
o = a // 10 % 10
y = a // 100

if b != o and b != y and o != y:
    print("barja raqamlar har xil")
else:
    print("raqamlar bir xil")