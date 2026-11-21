import rsa
import os

claves_generadas = False
while not claves_generadas:

    nombre = ""
    while not nombre:
        nombre = input("Nombre: ").strip()
        if not nombre:
            print("Error: El nombre no puede estar vacío. Inténtalo de nuevo.")

    min_primo = ''
    while not min_primo.lstrip('-').isdigit():
        min_primo =input('– Valor mínimo de cada primo usado para generar sus claves de RSA: ').strip()
    min_primo = int(min_primo)

    max_primo = ''
    while not (max_primo.lstrip('-').isdigit() and int(max_primo) > min_primo):
        max_primo =input('– Valor máximo de cada primo usado para generar sus claves de RSA: ').strip()
    max_primo = int(max_primo)

    digitos_padding = ''
    while not digitos_padding.isdigit():
        digitos_padding =input('– Número de cifras de padding para la comunicación con ese usuario: ').strip()
    digitos_padding = int(digitos_padding)


    try:
        n, e, d = rsa.generar_claves(min_primo,max_primo)
        claves_generadas = True
    except ValueError as Error:
        print(Error)



# creamos la carpeta si no existe
if not os.path.exists("Usuarios"):
    os.mkdir("Usuarios")

# guardamos la clave publica
with open("Usuarios/pub_" + nombre + ".txt", "w") as archivo:
    archivo.write(str(n) + "\n")
    archivo.write(str(e) + "\n")
    archivo.write(str(digitos_padding) + "\n")

# guardamos la clave privada
with open("Usuarios/priv_" + nombre + ".txt", "w") as archivo:
    archivo.write(str(d))