nome=input("nome do funcionário:")
salario=float(input("salario funcionario:"))
horas_extras=float(input("valor das horas extras:"))
valor_desconto=float(input("valor desconto:"))

total=(salario+ horas_extras)-valor_desconto
print("o funcionario tem a receber: $ total" , total)

