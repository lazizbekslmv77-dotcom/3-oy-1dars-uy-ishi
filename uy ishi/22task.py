a = abs(int(input("A (4 xonali son) = ")))

if a < 1000 or a > 9999:
    print("4 xonali son kiriting")
else:
    birinchi = a // 1000
    ikkinchi = a // 100 % 10
    uchinchi = a // 10 % 10
    oxirgi = a % 10

    if birinchi == oxirgi and ikkinchi == uchinchi:
        print("Ha, chapdan ham o'ngdan ham bir xil o'qiladi")
    else:
        print("Yo'q, chapdan va o'ngdan bir xil o'qilmaydi")