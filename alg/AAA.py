def e1():
    i = int(input("Insira sua idade: "))
    if i >= 5 and i <= 7:
        print("Categoria Infantil")
    elif i >= 8 and i <= 10:
        print("Categoria Juvenil")
    elif i >= 11 and i <= 15:
        print("Categoria Adolescente")
    elif i >= 16 and i <= 30:
        print("Categoria Adulto")
    elif i > 30:
        print("Categoria Senior")

def e2():
    i = int(input("Insira o código do produto: "))
    if i == 1:
        print("Sul")
    elif i == 2:
        print("Norte")
    elif i == 3:
        print("Leste")
    elif i == 4:
        print("Oeste")
    elif i == 5 or i == 6:
        print("Nordeste")
    elif i == 8 or i ==7 or i == 9:
        print("Sudeste")
    elif 10 < i < 20:
        print("Centro-Oeste")
    elif  21 > i > 30:
        print("Nordeste")
    else:
        print("Insira um numero válido")
e1()