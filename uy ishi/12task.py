a = int(input("A = "))
b = int(input("B = "))
c = int(input("C = "))
k = a
if b < k:
    k = b
if c < k:
    k = c
y = a + b + c - k

print("Ikki eng katta son yig'indisi:", y)