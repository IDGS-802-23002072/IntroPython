tupla = ("uno","dos","tres")
print(tupla)

tuplaVariosDatos = (12,True,23.5,"El gato",12+4j)
print(tuplaVariosDatos)

tuplaConTupla = (1,2,3,4,5,6,(1,2,3,4))
print(tuplaConTupla)

print(tuplaVariosDatos[3])
print(tuplaVariosDatos[-2])
print(tuplaVariosDatos[0:2])

# Desestructuración de tuplas
a,b,c = tupla
print(a,b,c)