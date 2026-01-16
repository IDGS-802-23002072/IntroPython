lista1 = ["Diario",33,9,5,True,"German",20.4]

print(lista1)
print(lista1[:])
print(lista1[2])
print(lista1[-1])
print(lista1[0:3])
print(lista1[3:])

# Agregar elementos a la lista (.append)
lista1.append("Vargas")
print(lista1)
# Agrega un elemento en una posicion especifica
lista1.insert(2, "Nadia")
print(lista1)

#
lista1.extend(["uno",1,1,False])
print(lista1)

#Eliminar la primera aparicion de ese valor en la lista
lista1.remove(33)
print(lista1)

#Elimina el ultimo elemento de la lista
lista1.pop()
print(lista1)

lista2 = ["tres", "cuatro"]
lista3 = lista1 + lista2
print(lista3)

print(lista2*4) #Imprime la lista 4 veces
lista4=[2,1,5,4,3]
print(lista4)
lista4.sort() #Ordena los elementos
print(lista4)

del lista4[0] #Eliminamos el elemento en la posición [0]
print(lista4)