maior = 0
menor = 0
i = 0
quantidade = int(input("Quantas pessoas você deseja digitar: "))

for i in range(1,quantidade + 1):
    idade = int(input(f"Escreva a idade da pessoa: "))
    if idade >= 18:
        maior += 1
    else:
        menor += 1
        
print(f"{maior} pessoas são maiores de 18 anos\n {menor} pessoas são menores de idade.")