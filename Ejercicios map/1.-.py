#1
#Dada la lista [1,2,3,4,5], crear otra lista con cada elemento multiplicado por 10
#usando map()

lista=[1,2,3,4,5]
lista_arreglada=list(map(lambda x : x*10,lista))
print(lista_arreglada)
