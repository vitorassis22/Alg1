def ex1():
    i = 0
    b = int(input("Numero de trabalhadores: "))
    soma = 0
    while i < b:
        a = float(input("Escreva seu salario: "))
        soma += a
        i += 1
        media = soma/i 
        
    print(f"a média salarial é: ${media}")
    
def ex2():
    votos = 0
    i = 0
    x = int(input("Insira o numero de pessoas: "))
    for i in range(x):
        y = int(input("Insira sua idade: "))
        if y >= 65 or (y >= 16 and y <18):
            a16 = input("deseja votar? ")
            if a16 == "sim" or "Sim":
                votos += 1
        elif y < 16: print("idade insuficiente")
        elif y >= 18: votos += 1
    print(votos)

def ex3():
    num = int(input("Insira um numero inteiro: "))
    for i in range(11):
         tabuada = num * i
         print(f"{num} x {i} = {tabuada}")

def ex4():
    idade = int(input("Insira a idade do nadador: "))
    match idade:
        case  idade if idade < 4:
            return "Idade insuficiente" 
        case idade if idade >= 4 and idade <= 6:
            return "Categoria Infantil A"
        case idade if 7 <= idade <= 9:
            return "Categoria Infantil B"
        case idade if 10 <= idade <= 14:
            return "Categoria Juvenil A"
        case idade if 15 <= idade <= 17:
            return "Categoria Juvenil B"
        case idade if idade >= 18:
            return "Categoria Adulta"
        
#categoria = print(ex4())


def ex5():
    sair = ""
    soma = 0
    i = 1
    while sair.lower() != "sim":
        num = float(input("Digite um numero qualquer: "))
        soma += num
        media = soma/i
        sair = input("Deseja sair? (sim/nao): ")
        i = i+1
    return media
#media = print(ex5())
