def mostrar_pares(numeros):
    for numero in numeros:
        if numero % 2 == 0:
            print(numero)
    print("Revision terminada")
#Recuerda que la fucion se llama fuera de su definicion
mostrar_pares([2,3,4,7,9])