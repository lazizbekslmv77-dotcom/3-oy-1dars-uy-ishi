a = int(input("A = "))
b = int(input("B = "))
c = int(input("C = "))
if (a < b and b < c) or (c < b and b < a):
    print("Ha, B soni A va C ning o'rtasida")
else:
    print("Yo'q, B soni A va C ning o'rtasida emas")