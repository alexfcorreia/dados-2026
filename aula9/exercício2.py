biblioteca = {
    "Use a Cabeça Java": {
        "autor": "Kathy Sierra",
        "ano": 2002,
        "status": "Disponível"
    },
    "O Pequeno Príncipe": {
        "autor": "Antoine de Saint-Exupéry",
        "ano": 1943,
        "status": "Disponível"
    },
    "A Culpa é das Estrelas": {
        "autor": "John Green",
        "ano": 2012,
        "status": "Disponível"
    },
    "1984": {
        "autor": "George Orwell",
        "ano": 1949,
        "status": "Disponível"
    },
    "Extraordinário": {
        "autor": "R. J. Palacio",
        "ano": 2012,
        "status": "Disponível"
    }
}

# 1. Exibir os livros
for titulo in biblioteca:
    livro = biblioteca.get(titulo)
    print("Título:", titulo)
    print("Autor:", livro.get("autor"))
    print("Ano:", livro.get("ano"))
    print("Status:", livro.get("status"))


# 2. Pesquisar um livro
pesquisa = input("Qual livro deseja pesquisar? ")
livro = biblioteca.get(pesquisa)

if livro == "não encontrado":
    print("Livro não encontrado.")
else:
    print("Título:", pesquisa)
    print("Autor:", livro.get("autor"))
    print("Ano:", livro.get("ano"))
    print("Status:", livro.get("status"))

# 3. Cadastrar um livro
novo_titulo = input("Digite o título do novo livro: ")

if biblioteca.get(novo_titulo) is None:
    autor = input("Digite o autor: ")
    ano = int(input("Digite o ano: "))

    biblioteca[novo_titulo] = {
        "autor": autor,
        "ano": ano,
        "status": "Disponível"
    }
    print("Livro cadastrado.")
else:
    print("Esse livro já está cadastrado.")

# 4. Alterar o autor
titulo = input("De qual livro deseja alterar o autor? ")
livro = biblioteca.get(titulo)

if livro is None:
    print("Livro não encontrado.")
else:
    novo_autor = input("Digite o novo autor: ")
    livro["autor"] = novo_autor
    print("Autor alterado.")

# 5. Excluir um livro
titulo = input("Qual livro deseja excluir? ")

if biblioteca.get(titulo) is None:
    print("Livro não encontrado.")
else:
    del biblioteca[titulo]
    print("Livro excluído.")

# 6. Exibir o total de livros
print("Total de livros cadastrados:", len(biblioteca))