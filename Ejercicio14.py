total = 0
for i in range(4):
    p = float(input("Precio: "))
    c = int(input("Cantidad: "))
    total += p * c
iva = total * 0.19
print("IVA:", iva)
print("Total:", total + iva)
