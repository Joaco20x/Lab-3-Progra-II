#1.-
# Crear una función generadora que devuelva los primeros 10 números pares usando
#yield y recorrerla con un for

def pares():
    cont=0
    for n in range(10):
        yield cont
        cont+=2
for p in pares():
    print(p)
