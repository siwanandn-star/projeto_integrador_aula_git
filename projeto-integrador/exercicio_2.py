print("----------------cadastro mercado---------------")
valor_compra=float(input("qual o valor da compra?"))
if(valor_compra>=200):
    total=valor_compra*0.10
    soma=valor_compra-total

    print("cliente recebeu desconto")
    print("cliente recebeu: $total" ,total)
    print("total da compra: $soma",soma)
else:
     print("voce nao recebeu desconto!")
    



#resolucao
valor_sem_desconto=float(input("digite o valor da compra?"))
desconto=valor_sem_desconto*0.10
if(valor_sem_desconto>=200):
    valor_sem_desconto=valor_sem_desconto-desconto
    print("voce recebeu desconto!")
    print("a sua compra ficou de $" , valor_sem_desconto)
    print("por apenas:$" , valor_final)
else:
    print("voce nao recebeu desconto!")