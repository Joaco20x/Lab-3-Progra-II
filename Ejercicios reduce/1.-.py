from functools import reduce
#1
#Sumar todos los elementos de la lista [5,10,15,20] usando reduce()

lista=[5,10,15,20]
lista_reducida=reduce(lambda a,b:a+b,lista)
print(lista_reducida)
