#Imprimir la tabla de multiplicar de un numero dado por el user usando un ciclo for

answer = input("Escribe el numero de la tabla: ")
for i in range(1,11):
    print(i, "x", answer, "=", (i * int(answer)))