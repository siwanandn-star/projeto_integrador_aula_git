print("--------------------------------------------")
peso=float(input("qual o seu peso? "))
altura=float(input("qual a sua altura?"))

IMC= peso/(altura**altura)
print("seu IMC:" , IMC)

if IMC>=30:
        print("obesidade")
elif IMC>=25:
       print("sobrepeso.")
elif IMC>=18.5:
       print("peso ideal.")
else:
       print("abaixo do peso")