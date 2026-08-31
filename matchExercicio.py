print("1-centimetros")
print("2-quilometros")
print("3-milimetros")
print("4-Sair")

opcao = int(input("Digite a opção que você gostaria: "))
resultado = float(input("digite o valor para ter uma metragem! "))

match opcao:
    case 1:
        print("1-centimetros")
        resultado *= 100
        print(resultado)

    case 2:
        print("2-quilometros")
        resultado /= 1000
        print(resultado)
    
    case 3:
        print("3-milimetros")
        resultado*=1000
        print(resultado)

    case _:
        print("opçao invalida!!")


 #resolucao do exercicio       

opcao= int(input("digite umas das opções acima"))