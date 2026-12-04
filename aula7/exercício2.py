#2) Escreva um programa que remova todos os elementos ímpares de uma lista.

numeros=[11,27,60,32,52,40,17,10]

#for i in numeros:
#   if i%2==0:
#        print(i)

for i in numeros:
    if i %2==0:
      numeros.remove(i)
        
print(numeros)        