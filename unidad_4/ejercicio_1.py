precio="120"
try:
    total = int(precio) + 30
    print(f"El total es{total}")
except ValueError:
    print("Error el precio debe ser un numero valido")

