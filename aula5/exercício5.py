palavra = (input("Digite uma palavra:"))
vogal = 0
for i in palavra:
    if i == "a" or i == "e" or i == " i" or i == "o" or i == "u":
        vogal = vogal + 1
print(f"Quantidade de vogais: {vogal}")