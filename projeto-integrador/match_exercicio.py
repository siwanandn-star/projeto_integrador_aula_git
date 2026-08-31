dia_da_semana=int(input("informe o dia semana de 1-7 para informar os dias da semana?"))
match dia_da_semana:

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
        print("dia invalido")

print("programa Encerrado")

#exercicio 3

mes=int(input("informe o mês do ano de 1-12 :"))
match mes:
    case 1:
        print("janeiro")
    case 2:
         print("fevereiro")
    case 3:
         print("março")
    case 4:
         print("abril")
    case 5:
       print("maio")
    case 6:
         print("junho")
    case 7:
         print("julho")
    case 8:
        print("agosto")
    case 9:
         print("setembro")
    case 10:
         print("outubro")
    case 11:
        print("novembro")
    case 12:
         print("dezembro")
    case _:
            print("mês invalido")
    
print("programa Encerrado")

#exercio 4

saldo=5000
caixa_eletronico=float(input("qual a opçao que vc vai escolher?"))
valor_saque=float(input("informe o valor do saque do saque:$"))

match caixa_eletronico:
    case 1:
        print("saldo")
    case 2:
        print("saque")
    case 3:
        print("depósito")
    case 4:
        print("Pix")
    case 5:
        print("sair")
