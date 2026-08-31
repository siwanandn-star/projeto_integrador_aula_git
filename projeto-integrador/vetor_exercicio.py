
frutas:list[str]=["maçã","Banana","laranja","uva"]
print(frutas)
print(frutas[0])
print(frutas[2])
print(len(frutas))
print(frutas[3])
print(frutas[len(frutas)-1]) #para sempre mostrar o ultimo da lista de forma automatizada.


print()
print("----------------------------lista de Alunos---------------------------------------------------------")

alunos:list[str]=["deadpool","hulk","viuva_negra","capitã_marvel","homem_aranha"]
print(alunos[0])
print(alunos[len(alunos)-1])
alunos[2]=input("digite o nome do novo aluno")
alunos.insert(1,"mulher_maravilha")
alunos.append("capitão_america")
print("-------------------------------")
print("alunos atualizados:" , alunos)
print(alunos)
print(len(alunos))


print("----------------------------lista de numeros---------------------------------------------------------")
numeros=[5,3,8,4,2]
print(numeros)
print(numeros[0])
print(numeros[3])
print(numeros[len(numeros)-1])
print(len(numeros))
numeros[1]=6


#exercicio 4

compras:list[str]=[]
produto_1=input("digite o primeiro produto:?")
produto_2=input("digite o segundo produto:?")
produto_3=input("digite o terceiro produto:?")

compras.append(produto_1)
compras.append(produto_2)
compras.append(produto_3)

print(len(produtos))
print(produto[0])
print(len(produtos)-1)
print(produtos)





