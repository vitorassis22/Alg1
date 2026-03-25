def e21():
    a = float(input("Insira um numero: "))
    b = float(input("Insira outro numero: "))
    if a > b:
        print(f"O menor número é {b}")
    elif a < b: 
        print(f"O menor número é {a}")
def e22():
    a = float(input("Insira um numero: "))
    b = float(input("Insira outro numero: "))
    c = float(input("Insira outro numero: "))
    lista = [a, b,c]
    print(f"O menor número é {min(lista)}")
def e23():
    a = float(input("Insira um numero: "))
    b = float(input("Insira um numero: "))
    i = 0
    for i in range(2):
        if a < b:
            b = a
            a = float(input("Insira um numero: "))
        else:
            a = b 
            b = float(input("Insira um numero: ")) 
    i += i
    if a < b: print(f"O menor número é{a}") 
    else: print(f"O menor número é{b}")
def e24():
    a = float(input("Insira um numero: "))
    b = float(input("Insira um numero: "))
    c = float(input("Insira um numero: "))
    lista = [a,b,c]
    lista.sort()
    print(f"o menor é {lista[0]} e o segundo menor é {lista[1]}")     
e24()

def e212():
    a = float(input("insira um numero: "))
    b = float(input("insira um numero: "))
    c = float(input("insira um numero: "))
    d = float(input("insira um numero: "))
    e = float(input("insira um numero: "))
    lista = [a,b,c,d,e]
    int(c)
    c = 0
    lista2 = []
    for i in lista:
        if i > 10 and i < 17:
            c += 1
            lista2.append(i)
    print(c)
    print(lista2)

def e213():
    a = float(input("insira um numero: "))
    b = float(input("insira um numero: "))
    c = float(input("insira um numero: "))
    d = float(input("insira um numero: "))
    e = float(input("insira um numero: "))
    lista = [a,b,c,d,e]
    int(c)
    int(d)
    d = 0
    c = 0
    lista2 = []
    for i in lista:
        if i > 100:
            c += 1
    for i in lista:
        if i < 17 or i > 100:
            d += 1       
    print(c)
    print(d)

    