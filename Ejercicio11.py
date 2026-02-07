p1 = float(input("Parcial 1: "))
p2 = float(input("Parcial 2: "))
p3 = float(input("Parcial 3: "))
ex = float(input("Examen final: "))
tr = float(input("Trabajo final: "))
prom = (p1 + p2 + p3) / 3
print("Nota final:", prom*0.55 + ex*0.30 + tr*0.15)
