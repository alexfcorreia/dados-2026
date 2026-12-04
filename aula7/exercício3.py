#3)Ler uma lista de 10 números e mostre-os na ordem invertida.

lista = [10,20,30,40,50,60,70,80,90,100]
nova_lista= []

for i in lista[::-1]:
    nova_lista.append(i)

print (nova_lista)