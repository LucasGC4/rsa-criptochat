from rsa import ataque_texto_elegido

with open("X.txt", "r", encoding="utf-8") as archivo: # leemos el archivo
    contenido = archivo.read()

# sacamos la clave publica
claves = contenido.split(":")[1].split()
n = int(claves[0])
e = int(claves[1])

# guardamos los numeros cifrados en una lista
numeros = contenido.split("X:")[1].split()
lista = []

for numero in numeros:
    lista.append(int(numero))

# desciframos el mensaje
mensaje = ataque_texto_elegido(lista, n, e)
print(mensaje)