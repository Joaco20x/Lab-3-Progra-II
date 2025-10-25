#3
#Crear una clase que genere los cuadrados de los números del 1 al 10 sin usar iter(),
#pero proporcionando un método que devuelva la lista completa

class cuadrados():
    def lista():
        return list(map(lambda x : x**2, [1,2,3,4,5,6,7,8,9,10] ))
print(cuadrados.lista())
