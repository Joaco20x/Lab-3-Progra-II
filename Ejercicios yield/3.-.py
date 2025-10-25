#3.-
#Crear una clase con un método __iter__() que use yield para generar los cua-
#drados de los números del 1 al 10

class cuadrados():
    def __iter__(self):
        for i in range(1,11):
            yield i**2
for p in cuadrados():
    print(p)
