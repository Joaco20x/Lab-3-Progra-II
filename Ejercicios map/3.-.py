#3
#Dada la lista [üno","dos","tres"], crear otra lista con la longitud de cada pa-
#labra usando map()

lista=["üno","dos","tres"]
lista_arreglada=list(map(lambda x : len(x), lista))
print(lista_arreglada)
