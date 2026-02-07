nombre = input("Nombre: ")
programa = input("Programa: ")
suma = 0
for i in range(5):
    suma += float(input("Nota: "))
print("Nombre:", nombre)
print("Programa:", programa)
print("Promedio:", suma / 5)