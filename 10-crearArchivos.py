from io import open

lectura = ""
texto = open("C:/Users/swagc/OneDrive/Documentos/Python.txt","r") # indica la ruta
lectura = texto.readlines()
print(type(lectura))
print(lectura)
for i in lectura:
    print(i)
texto.close()
