#criando uma matriz em typescript
#uma matriz em pytin é declarada como list[list[int]]-umvetor de vetors

numeros:list[list[int]]=[
[10,20,30],
[40,50,60],
[70,80,90]]

#cada linha é um vetor interno:
print(numeros[0])
print(numeros[1])
print(numeros[2])


#ACESSANDO ELEMENTOS EM MATRIZ
#PARA ACESSAR UM ELEMENTO, USAMOS DOIS ÍNDICES:LINHA E COLUNA:
numeros:list[list[ str]]=[
["ana","bia","caio"],
["bil","ane","ita"],
["cai","tio","cao"]]

print(numeros[0][1])
print(numeros[0][1])
print(numeros[0][1])

#A SINTAXE É : MATRIZ [LINHA][COLUNA]

numeros:list[list[int]]=[
[10,20,30],
[40,50,60],
[70,80,90]]

print(numeros[0][0])
print(numeros[1][2])

numeros:list[list[int]]=[
[10,20,30], #LINHA0
[40,50,60], #LINHA1
[70,80,90]] #LINHA2
print(numeros[2][1]) #SAIDA 80

#ALTERANDO O VALOR NA POSIÇÃO 

numeros[1][0]=100
print("depois:")
print(numeros)

print(numeros[0])
print(numeros[1])

# numeros[1][0]=novo valor
# numeros[1][0] -> linha 1, coluna 0
                                      #valor alterado: 40-> 100

total_linhas=len(numeros)
print(total_linhas)

                                       #quantidades de colunas

colunas=len(numeros[0])
print(colunas)

#               PERCORRENDO UMA LINHA COM FOR
#PODEMOS USAR UM "FOR" PARA PERCORRER TODOS OS ELEMENTOS DE UMA LINHA

for col in range(len(numeros[0])):
    print(numeros[0][col])

#como percorrer toda a matriz?

for i in range(len(numeros)):
    for j in range (len(numeros[i])):
        print(numeros[i][j])