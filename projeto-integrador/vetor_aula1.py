alunos = [ "Ana","Bruno","Carlos","Daniela","Eduardo"]
print(alunos[1]),
print(alunos[4]), 
notas=[8,7.5,9,6]
presencas =[True,True,False,True]


frutas=["maçã","Banana","laranja","uva"]
print(frutas)



#vetor de textos
nomes:list[str]=["ana","Bruno","Carlos"]

#vetor de numeros
notas:list[int]=[9,7,9]
notas:list[float]=[9,7,9]

#vetor de valores logicos
concluidos:list[bool]=[True,False,True]

# A Tipagem ajuda a evitar que valores incompativéis sejam adcionados ao vetor.

print(alunos[0])
print(alunos[1])
print(alunos[2])

alunos:list[str] = [ "Ana","Bruno","Carlos","Daniela","Eduardo"]
notas:list[float]=[7.5,4.0,2.1]
print(notas)
alunos[1]="Beatriz"
print(alunos)
notas[2]=8.2
print(notas)

#propriedade length( a propriedade len informa a quantidade de elementos do vetor.)

frutas:list[str]=["maçã","Banana","laranja"]
print(len(frutas))

#conhecendo a propriedade append
#o metodo Append() adciona um elemento no final do vetor.
nome:list[str]=["Ana","Bruno"]
nomes.append("lucas")
print(nomes)

   #conhecendo o metodo insert
   #metodo insert adciona um elemento na posiçao escolhida do vetor.

nomes:list[str]=["Bruno,Carlos"]
nomes.insert(0,"Ana")
print(nomes)

nomes:list[str]=["maria", "carlos","joao"]
nomes.insert(2,"caio")
print(nomes)

#conhecendo o metodo pop
#o metodo pop () remove o ultimo elemento do vetor.

nomes:list[str]=["Ana","Bruno","carlos"]
nomes.pop()
print(nomes)

#conhecendo o metodo remove
nomes:list[str]=["ana","Bruno","Carlos"]
nomes.remove("ana")
print(nomes)

nomes:list[str]=["Ana","Bruno","Carlos","Daniela","Eduardo"]
nomes.remove("Daniela")
print(nomes)

#adcionando dados informados pelo usuario
nomes:list[str]=[]
nome1=input("digite o primeiro nome :")
nome2=input("digite o segundo nome :")
nome3=input("digite o terceiro nome :")

nomes.append(nome1)
nomes.append(nome2)
nomes.append(nome3)

print(nomes)

