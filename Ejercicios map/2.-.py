#2
#Convertir la lista de grados Celsius [0, 10, 20, 30] a Fahrenheit usando map()
#y una función lambda

Celsius=[0,10,20,30]
Fahrenheit=list(map(lambda x : (x*1.8) + 32 , Celsius))
print(Fahrenheit)
