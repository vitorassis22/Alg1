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
    i = 0
    for i in range(1):
        match(a,b,c):
            case a,b,c if a < b or a < c and a > c or a > b:
                print(f"Os dois menores numeros sao: {min(a,b,c)} e {a}")
            case a,b,c if b < a or b < c and b > c or b > a:
                print(f"Os dois menores numeros sao: {min(a,b,c)} e {b}")
            case a,b,c if c < a or c < b and c > b or c > a:
                print(f"Os dois menores numeros sao: {min(a,b,c)} e {c}")
                
    #     if a < b:
    #         b = a
    #         c = b
    #         a = float(input("Insira um numero: "))
    #         if c < b and c < a:
    #             print(f"Os dois menores números são {c}, {b}")
    #     else:
    #         a = b 
    #         b = float(input("Insira um numero: ")) 
    # i += i
    # if a < b: print(f"Os dois menores números são {a}, {b}") 
    # else: print(f"Os dois menores números são {b}, {a}")
e24()