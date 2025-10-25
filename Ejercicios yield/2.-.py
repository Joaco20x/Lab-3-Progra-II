#2.-
#Crear una función generadora que reciba una lista de números y devuelva solo los
#números impares usando yield.

def generadora(lista):
    for n in lista:
        if n%2!=0:
            yield n
for p in generadora([1,2,3,4,5,6,7,8,9]):
    print(p)
