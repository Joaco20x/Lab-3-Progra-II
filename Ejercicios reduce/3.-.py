from functools import reduce
#3
#Encontrar el número mayor de la lista [7,3,9,1,5] usando reduce()

lista=[7,3,9,1,5]
lista_reducida=reduce(lambda a,b: a if a>b else b,lista)
print(lista_reducida)
