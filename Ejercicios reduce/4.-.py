from functools import reduce
#4
#Concatenar todas las cadenas de la lista ["Hola", , "Mundo", ¡"] usando reduce()

lista = ["Hola", " ", "Mundo", "!"]
concatenado = reduce(lambda a, b: a + b, lista)
print(concatenado)
