opcao=int(input("qual o seu pastel?"))
match opcao:
    case 1:
        print("pastel de frango catupiry")
    case 2:
        print("pastel de pizza")
    case 3:
        print("pastel de morango com nutella")

opcao=int(input("qual a sua bebida?"))
match opcao:
    case 1:
        print("coca cola?")
    case 2:
        print("fanta laranja")
    case 3:
        print("fanta guaraná?")

opcao=int(input("forma de pagamento?"))
match opcao:
    case 1:
        print("debito")
    case 2:
        print("credito")
    case 3:
        print("dinheiro")


#exemplo 1

codigo = int(input("digite seu codigo:"))

match codigo:
        case 200:
            print("sucesso")
        case 300:
            print("erro")
        case _:
            print("codigo nao esta dentro das especificações")
print("programa encerrado")

#exercicio 1 
opcao=int(input("digite sua opção"))

match opcao:
    case 1:
        print("cadastro")
    case 2:
        print("consulta")
    case 3:
        print("sair")
    case _:
        print("sair")

print("programa encerrado")

#exercicio 2

dia_da_semana=int(input("informe o dia semana?"))

match opcao:
    case 1:
        print("domingo")
    case 2:
        print("segunda")
    case 3:
        print("terça")
    case 4:
        print("quarta")
    case 5:
        print("quinta")
    case 6:
        print("sexta")
    case 7:
        print("sabado")
    case _:
        print("opção invalida")

print("programa Encerrado")
