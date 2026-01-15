cadena = ""
x = 0
a = input("Anota un numero: ")
b = input("Anota otro: ")

while x < int(b):
    x+= 1
    cadena+= str(a)+("+")
print(cadena, "=", str(int(a)*int(b)))