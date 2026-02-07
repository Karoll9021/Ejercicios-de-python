venta = float(input("Monto venta: "))
iva = venta * 0.19
total = venta + iva
pago = float(input("Pago cliente: "))
print("IVA:", iva)
print("Total:", total)
print("Cambio:", pago - total)
