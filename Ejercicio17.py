salario = float(input("Salario: "))
ahorro = float(input("Ahorro: "))
eps = salario * 0.125
pension = salario * 0.16
print("Total a recibir:", salario - eps - pension - ahorro)