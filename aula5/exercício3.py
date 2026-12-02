quantidade = 0
soma = 0
numero = 0
resposta = "s"


while resposta == "S" or resposta == "s":
    numero = float(input("Digite o número  "))
    quantidade += 1
    soma += numero
    resposta = input("Digite S ou s para continuar")
    
    
media = soma / quantidade

print(f"A soma total foi {soma} e a média foi {media}")