#A padaria Hotpão vende uma certa quantidade de pães franceses e uma quantidade de broas a cada dia. Cada pãozinho custa R$ 0,50 e a broa custa
#R$ 5,00. Ao final do dia, o dono quer saber quanto arrecadou com a venda dos pães e broas (juntos), e quanto deve guardar numa conta de poupança
#(10% do total arrecadado). Você foi contratado para fazer os cálculos para o dono. Com base nestes fatos, faça um algoritmo para ler as quantidades de
#pães e de broas, e depois calcular os dados solicitados.

paes = int(input("Digite a quantidade de pães franceses vendidos:"))
broa = int(input("Digite a quantidade de Broas vendidas:"))
total = paes * 0.5 + broa * 5
poupanca = total *0.1
print(f"O valor total arreacadado foi de: R${total:.2f}")
print(f"O valor para investimento em conta poupança é de: R${poupanca:.2f}")