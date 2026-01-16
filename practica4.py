import os

def menu():
    lista1 = []
    for i in range(1,21):
     answer = input("Ingresa el numero: ")
     lista1.append(int(answer))
    
    lista1.sort()
    print("Lista Ordenada:", lista1)#Lista ordenada
    
    pares = []
    impares = []
    for i in range(20):
        print("El numero",lista1[i],"se repite:", lista1.count(lista1[i]))
        if lista1[i] % 2 == 0:
            pares.append(lista1[i])
        else:
            impares.append(lista1[i])
    print("Pares:", pares)
    print("Impares:", impares)
    

def main():
    menu()

if __name__ == "__main__":
    main()
    