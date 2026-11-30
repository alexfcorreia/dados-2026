numero1 = int(input("Digite um número:"))
numero2 = int(input("Digite outro número:"))
if (numero1 != 0 and numero1 % numero2 == 0) or (numero2 != 0 and numero2 % numero1 ==0):
    print ("Um número é múltiplo do outro.")
else:
    print ("Nenhum número é múltiplo do outro.")