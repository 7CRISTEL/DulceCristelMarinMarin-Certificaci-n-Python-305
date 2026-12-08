def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b
try:
    num1 = float(input("Escribe el primer numero: "))
    num2 = float(input("Escribe el segundo numero: "))
except ValueError:
    print("Error debes escribir solo numeros")
else:
    print(f"\nsuma: {num1} + {num2} = {sumar(num1, num2)}")
    print(f"\nresta: {num1} - {num2} = {restar(num1, num2)}")
    print(f"\nmultiplicacion: {num1} * {num2} = {multiplicar(num1, num2)}")
try:
    resultado_div = dividir(num1, num2)
except ZeroDivisionError:
    print("No se puede dividir entre 0")
else:
    print(f"\ndivision: {num1} / {num2} = {resultado_div}")
finally:
    print("\nPrograma terminado")





