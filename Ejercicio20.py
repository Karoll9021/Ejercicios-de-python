precio = float(input("Precio unitario: "))
cantidad = int(input("Cantidad: "))
sub = precio * cantidad
iva = sub * 0.19
print("Subtotal:", sub)
print("IVA:", iva)
print("Total:", sub + iva)
