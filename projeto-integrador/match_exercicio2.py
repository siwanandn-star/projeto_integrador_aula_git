

saldo=float(input("digite o valor em conta:"))
caixa_eletronico=float(input("qual a opçao que vc vai escolher?"))
valor_saque=float(input("informe o valor do saque do saque:$"))
print("seu saldo atual é de :$",(saldo - valor_saque))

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
    case _:("opção invalida")
