nomes = ["Ana", "Roberto", "Carlos", "Sandro"]

procurar = input("Digite o nome a ser procurado:")

for nome in nomes:
    if procurar == nome:
        print("Nome encontrado!")
        break
else:
    print("Nome não encontrafo!")