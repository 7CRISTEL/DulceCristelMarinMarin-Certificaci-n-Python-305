import sys
if len (sys.argv) != 3:
    sys.exit("Uso: python practica_2.py NUMERO")
numero= float(sys.argv[1])
numero= float(sys.argv[2])
resultado= numero + numero
print(f"La suma es",resultado)
