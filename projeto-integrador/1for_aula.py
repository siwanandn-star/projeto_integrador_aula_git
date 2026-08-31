#o for pode utilizar seu contador como indice do vetor!

alunos:list[str]=["ana","Bruno","carlos"]
for i in range(len(alunos)):
    print(alunos[i])

#exibindo o indice e elemento:
#podemos mostrar o indice junto com o valor:
frutas:list[str]=["maca","banana","laranja"]
for i in range(len(frutas)):
    print("indice:" , i)
    print("fruta:" , frutas[i])

#exibindo uma lista numerada
#o índice começa em zero,mas podemos apresentar uma numeração começandoem em um.

produtos:list[str]=["arroz","feijao","leite"]
for i in range(len(produtos)):
    print(i+1,"-", produtos[i])

#o índice continua sendo i, mas a numeração exibida é  i+1.



#CADASTRANDO VALORES COM FOR:
#PODEMOS UTILIZAR UM LAÇO PARA SOLICITAR VÃRIOS VALORES.

nomes:list[str]=[]
for i in range(5):
    nome=input("digite um nome:")
    nomes.append(nome)
print(nomes)

#O CODIGO SOLICITA CINCO NOMES E ADCIONA CADA UM AO VETOR.


#==================CADASTRO COM NUMERACAO=====================#
#podemos mostrar qual valor esta sendo solicitado.
nomes:list[str]=[]
for i in range(5):
    nome=input("digite o nome:")
    print(i+1, "-" , nome)
    nomes.append(nome)
print(nomes)



#cadastrar e DEPOIS LISTAR


alunos:list[str]=[]

for i in range(3):
    nome=input("digite o nome do aluno")
    print(i+1,"-", nome)
    alunos.append(nome)
    print("=====================ALUNOS=================")
for i in range(len(alunos)):
    print(i+1, "-" , alunos[i])

#o primeiro laço cadastra os valores.
#o segundo laço exibe os valores cadastros.



#CONTADOR ELEMENTOS
#UM CONTADOR PODE REGISTRAR QUANTOS ELEMENTOS ATENDEM A UMA CONDIÇAO

idades:list[int]=[15,18,21,12,30]
maioridade=0
for i in range(len(idades)):
    if(idades[i]>=18):
        maioridade+=1
print("maiores de idade:",maioridade)

idades:list[int]=[20,18,14,41,12,74,89,19]
maioridade=0
for i in range(len(idades)):
    if(idades[i]>=18):
       maioridade+=1
print("maiores de idade:", maioridade)



#pesquisa sequencial

nomes:list[str]=["ana","Bruno","carlos"]
pesquisa="carlos"
encontrado=False

for i in range(len(nomes)):
    if(nomes[i]==pesquisa):
     encontrado =True
    print("encontrado:" , pesquisa)


nomes:list[str]=["banana","maça","uva","pera"]
pesquisa="uva"
encontrado=False

for i in range(len(nomes)):
    if(nomes[i]==pesquisa):
     encontrado=True
     print("encontrado:" , pesquisa)


#encontrando a posição
#tambem podemos guardar o indice onde o elemento foi encontrado

nomes:list[str]=["pedro","bruno","bia","maria"]
pesquisa="bia"
posicao=-1

for i in range (len(nomes)):
    if(nomes[i]==pesquisa):
        posicao=i
print("encontrado na posicao:" , posicao)

#usamos-1 para representar que menhuma posição foi encontrada.




#==============================================================================================
#interropendo a pesquisa com Break
#depois de encontrar o elemento , nao precisamos continuar pesquisando.

for i in range(len(nomes)):
    if(nomes[i]==pesquisa):
        posicao=i
        print(posicao)
        break
#O BREAK ENCERRA O LAÇO


#========================ENCONTRADO O MAOIR VALOR======================

#considere:
numeros:list[int]=[8,3,16,6,10]
#começamos considerando que o primeiro elemento é o maior.

maior=numeros[0]
#depois comparamos os demais:

for i in range(len(numeros)):
    if(numeros[i]>maior):
        maior=numeros[i]
print("maior valor:" , maior)

numeros:list[int]=[6,4,8,2,9]
maior=numeros[0]
for i in range (len(numeros)):
    if(numeros[i]>maior):
        maior=numeros[i]
print("maior valor:" , maior)

numeros:list[float]=[20,89,47,37,67,30]
maior=numeros[0]
for i in range (len(numeros)):
    if(numeros[i]>maior):
        maior=numeros[i]
print("maior valor:" , maior)



#encontrado o maior valor




