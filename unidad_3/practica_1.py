plantilla="|Nombre|{}|edad|{}|peso|{:.2f}"
cliente="Cris"
edad=16
peso=75
expresion=plantilla.format(cliente, edad, peso)
print(expresion)