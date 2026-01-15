import os

def suma(a,b):
    return print("La suma de",a,"más",b,"es de:",a + b)

def multiplicacion(a,b):
    return print("La multiplicación de",a,"por",b,"es de:",a * b)

def division(a,b):
    return print("La división de",a,"entre",b,"es de:",a / b)

def resta(a,b):
    return print("La resta de",a,"menos",b,"es de",a - b)

def menu():
     print('''
          ------ Menú ------
          1.- Suma 
          2.- Resta
          3.- Multiplicacion
          4.- Division
          5.- Salir
          ''')
     
     answer = input("Ingresa la accion: ")
     os.system("cls")
     return answer

def main():
    answer = menu()
    
    if int(answer) == 1:
        a = int(input("Ingrese el primer numero: "))
        b = int(input("Ingrese el segundo numero: "))
        suma(a,b)
    elif int(answer) == 2:
        a = int(input("Ingrese el primer numero: "))
        b = int(input("Ingrese el segundo numero: "))
        resta(a,b)
    elif int(answer) == 3:
        a = int(input("Ingrese el primer numero: "))
        b = int(input("Ingrese el segundo numero: "))
        multiplicacion(a,b)
    elif int(answer) == 4:
        a = int(input("Ingrese el primer numero: "))
        b = int(input("Ingrese el segundo numero: "))
        division(a,b)
    elif int(answer) == 5:
        print("Finalizado")
        return
    else:
       answer=  menu()
    main()    
    
if __name__ == "__main__":
    main()
    
