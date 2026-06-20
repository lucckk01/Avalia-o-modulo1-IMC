

import os

os.system("cls")
print("-----------calculo-de-IMC-----------")
print("------------------------------------")
peso = float(input("informe seu peso para o calculo : "))
altura=float(input("informe sua altura para o calculo : "))

IMC = peso / (altura ** 2)

print (f"seu IMC é de {IMC:.2f}")

if IMC <= 18.5:
    print("infelizmente voce esta abaixo do peso.")

elif IMC <= 24.9:
    print("felizmente voce esta com o peso normal.")

elif IMC <= 29.9:
    print("infelizmente voce esta sobrepeso.")

elif IMC <= 34.9:
    print("infelizmente voce esta com obesidade grau 1 (procure um medico!).")

elif IMC <= 39.9:
    print("infelizmente voce est com obesidade grau 2 (procure um medico!).")

else :
    print("voce esta com obesidade grau 3 (procure um medico!).")
