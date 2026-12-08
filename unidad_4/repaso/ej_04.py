def convertir_a_metros(texto):
    try:
        centimetros = float(texto)
    except ValueError:
        print("Error: ingresa una cantidad numérica válida")
    else:
        metros = centimetros / 100
        print(f"{metros} m")

convertir_a_metros("250")
convertir_a_metros("dos")
