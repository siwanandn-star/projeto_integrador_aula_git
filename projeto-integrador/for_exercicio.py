for i in range(1,11): #comeca do 0
    print(i)


for i in range(20,0,-1):
 #range(inicio,fim,step de executar)
    print(i)

for i in range(50,0,-2):
    print(i)


#resolucao
for i in range(0,51, 2):
    print(i)

    

#resolucao

tabuada=int(input("insira o valor da tabuada: "))
for i in range (0,11,):
    print(f"{tabuada} x {i} =" , tabuada * i)


#atividade

soma = 0
for i in range(0,101):
    soma+=i
    print(soma)


#atividade

alunos=int(input("qual a quantidade de aluno:?"))
total = 0

for i in range (alunos):
    nota = float(input("qual a nota do aluno"))
    total += nota
print("média da nota da turma é: " , total/alunos)
