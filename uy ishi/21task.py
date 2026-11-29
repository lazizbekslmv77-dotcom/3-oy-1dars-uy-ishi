a = abs(int(input("A (3 xonali son) = ")))

if a < 100 or a > 999:
    print("3 xonali son kiriting")
else:
    yuz = a // 100
    on = a // 10 % 10
    bir = a % 10

    if yuz < on and on < bir:
        print("Raqamlari o'sish tartibida")
    elif yuz > on and on > bir:
        print("Raqamlari kamayish tartibida")
    else:
        print("Raqamlari o'sish ham, kamayish ham tartibida emas")