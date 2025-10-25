from functools import reduce
#2
#Multiplicar todos los elementos de la lista [2,3,4] usando reduce()

lista=[2,3,4]
lista_reducida= reduce(lambda a,b: a*b,lista)
print(lista_reducida)
