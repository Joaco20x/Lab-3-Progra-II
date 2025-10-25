#4
#Crear un iterador que recorra los elementos de una lista de cadenas y devuelva
#cada cadena en mayúsculas

cadenas=["abc","a","bfjg","djef","f","g"]
iterador= iter(cadenas)

for n in iterador:
    n=n.upper()
    print(n)
