#4
#Crear una función generadora que genere la serie de Fibonacci hasta el décimo
#elemento usando yield

def fibonachi(n):
    a=0
    b=1
    contador=0
    while contador < n:
        yield  a
        a, b= b, a+b
        contador+=1
for n in fibonachi(10):
    print(n)
