monto = float(input("Monto préstamo: "))
interes = monto * 0.05
print("Interés anual:", interes)
print("Interés trimestral:", interes / 4)
print("Interés mensual:", interes / 12)
print("Total a pagar:", monto + interes*5)