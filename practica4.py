import os

def menu():
    lista1 = []
    for i in range(1,21):
     answer = input("Ingresa el numero: ")
     lista1.append(int(answer))
    
    lista1.sort()
    print("Lista Ordenada:", lista1)#Lista ordenada
    
    for i in range(20):
        print("El numero",lista1[i],"se repite:", lista1.count(lista1[i]))

def main():
    menu()

if __name__ == "__main__":
    main()
    