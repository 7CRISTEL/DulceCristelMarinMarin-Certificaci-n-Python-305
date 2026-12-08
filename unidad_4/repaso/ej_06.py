from edades import validar_edad

for edad in (0, 120, 121):
    try:
        resultado = validar_edad(edad)
        print(f"Edad válida: {resultado}")
    except ValueError as error:
        print(f"Error con {edad}: {error}")
