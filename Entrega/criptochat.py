import rsa
import sys

# comrpobamos que se hayan introducido dos usuarios
if len(sys.argv) == 3:
    usuario1 = sys.argv[1]
    usuario2 = sys.argv[2]

    print("Usuario 1:", usuario1)
    print("Usuario 2:", usuario2)

    # archivos de los usuarios
    publica1 = "Usuarios/pub_" + usuario1 + ".txt"
    privada1 = "Usuarios/priv_" + usuario1 + ".txt"
    publica2 = "Usuarios/pub_" + usuario2 + ".txt"

    # intentamos abrir los archivos (podrían no exitir)
    try:
        with open(publica1, "r") as archivo:
            datos_publica1 = archivo.readlines()

        with open(privada1, "r") as archivo:
            datos_privada1 = archivo.readlines()

        with open(publica2, "r") as archivo:
            datos_publica2 = archivo.readlines()

        # claves del usuario 1
        n1 = int(datos_publica1[0])
        e1 = int(datos_publica1[1])
        padding1 = int(datos_publica1[2])
        d1 = int(datos_privada1[0])

        # claves del usuario 2
        n2 = int(datos_publica2[0])
        e2 = int(datos_publica2[1])
        padding2 = int(datos_publica2[2])

    except FileNotFoundError:
        print("Error: falta algún archivo de los usuarios")

    except (ValueError, IndexError):
        print("Error: los archivos de claves son incorrectos")

    else:
        print("Claves cargadas correctamente")

        opcion = ""
        while opcion != "S":
            opcion = input("Cifrar (C), Descifrar (D) o Salir (S): ").strip().upper()

            if opcion == "C":
                mensaje = input("Escribe el mensaje que quieres cifrar: ")
                try:
                    cifrado = rsa.cifrar_cadena_rsa(mensaje, n2, e2, padding2)
                    # pasamos la lista a texto para mostrar los numeros separados por espacios
                    texto_cifrado = ""
                    for numero in cifrado:
                        texto_cifrado += str(numero) + " "
                    print("Mensaje cifrado:", texto_cifrado.strip())

                except ValueError:
                    print("Error: no se ha podido cifrar el mensaje")

            elif opcion == "D":
                texto = input("Introduce el mensaje cifrado: ")

                numeros = texto.split()
                lista = []
                try:
                    for numero in numeros:
                        lista.append(int(numero))
                        
                    # usamos nuestra clave privada para recuperar el mensaje que nos han enviado
                    mensaje = rsa.descifrar_cadena_rsa(lista, n1, d1, padding1)
                    print("Mensaje descifrado:", mensaje)
                except ValueError:
                    print("Error: el mensaje cifrado no es válido")

            elif opcion == "S":
                print("Saliendo del programa")

            else:
                print("Opción incorrecta")
else:
    print("Error: tienes que introducir dos usuarios")