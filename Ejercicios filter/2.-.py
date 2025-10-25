#2
#Filtrar las palabras que empiezan con “p” de la lista ["perro","gato","pato","hamster"].

lista=["perro","gato","pato","hamster"]
lista_filtrada=list(filter(lambda x: x[0]=="p", lista))
print(lista_filtrada)
