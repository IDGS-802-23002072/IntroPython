import os

def saludar(nombre):
    #Funcion que saluda a la persona cuyo nombre se pasa como argumento
    return f"Hola, {nombre}"

def sumar(a,b):
    #Funcion que devuelve la suma de dos numeros
    return a+b

os.system("cls")
os.system("pause") # Con esto haces que tenga que dar a una tecla para continuar

def main():
    os.system("cls")
    saludar("Juan")
    resultado_suma = sumar(5,7)
    print("La suma de 5 y 7 es:", resultado_suma)
    
if __name__ == "__main__":
    main()