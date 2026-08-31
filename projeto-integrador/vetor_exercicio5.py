compras:list[str]=[]
produto_1=input("digite o primeiro produto:?")
produto_2=input("digite o segundo produto:?")
produto_3=input("digite o terceiro produto:?")

compras.append(produto_1)
compras.append(produto_2)
compras.append(produto_3)

print("\n========= lista de compras===============")
print("todos os produtos" ,compras)
print("total de compras:" , len(compras))
print("primeiro produto" ,compras[0])
print("ultimo produto" , compras [len(compras)-1])




print("================exercício1===================")

nomes=["ana","bruno","carlos","daniela"]
frutas=["banana","pera","uva","maça"]
for i in range(len(nomes)):
    print(i+1,"-" , nomes[i])
for i in range(len(frutas)):
    print(i+1,"-" , frutas[i])    
    
print("=================exercício2========================")

lista_compras=["arroz","leite","feijao","macarrao"]
for i in range(len(lista_compras)):
    print(i+1,"-" , lista_compras[i])
print("total de produtos:" , len(lista_compras))


print("====================exercício3=========================================")

cidades:list[str]=[]
for i in range(5):
    nome_cidade=input("digite o nome da cidade?")
    print(i+1, "-" , nome_cidade)
    cidades.append(nome_cidade)
    print("==================== CIDADES================")
for i in range(len(cidades)):
    print(i+1, "-" , cidades[i])