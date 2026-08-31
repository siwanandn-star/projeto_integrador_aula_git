valor_saldo=float(input("QUAL O VALOR DO SAQUE:"))
if(valor_saldo>=2000):
    print("valor do saldo:")
    print("saque autorizado:")
else:
    print("não há saldo suficiente" , valor_saldo )

#RESOLUCAO
saldo=5000
valor_saque=float(input("informe o valor do saque do saque:$"))
if(valor_saque<=saldo):
    print("saque autorizado com sucesso!")
    print("seu saldo atual é de :$",(saldo - valor_saque))
else:
    print("saldo insuficente")
    print("seu saldo atual é de: $" , saldo)


    saldo=2000
    valor_saque=float(input("qual o valor que vc quer sacar hj?"))
    if(valor_saque<=saldo):
        print("saque autorizado com sucesso!")
        print("seu saldo atual é de: $ ,(saldo - valor_saque)")
    else:
        print("saldo insuficiente")
        print("seu saldo é de: $ , saldo")
