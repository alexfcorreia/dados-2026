produtos = []
quantidades = []

while True:
    try:
        nome = input("Digite o nome do produto: ").strip()

        if nome == "":
            raise ValueError("O nome do produto não pode ficar vazio.")

        quantidade = int(input("Digite a quantidade em estoque: "))

        if quantidade < 0:
            raise ValueError("A quantidade não pode ser negativa.")

        if quantidade > 1000:
            raise ValueError("A quantidade não pode ser maior que 1000.")

    except ValueError as erro:
        print(f"Cadastro inválido: {erro}")

    else:
        produtos.append(nome)
        quantidades.append(quantidade)
        print("Produto cadastrado.")

    resposta = input("Deseja cadastrar outro produto? (S/N): ").strip().lower()

    if resposta != "s":
        break

print("\nProdutos em estoque:")
total = 0

for i in range(len(produtos)):
    print(f"{produtos[i]}: {quantidades[i]} unidade(s)")
    total += quantidades[i]

print(f"\nTotal em estoque: {total} unidade(s)")