compra = float(input("Valor de la compra: "))
descuento = compra * 0.10
subtotal = compra - descuento
iva = subtotal * 0.19
print("IVA:", iva)
print("Total:", subtotal + iva)