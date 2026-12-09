def mostrar_linha(n):
    for i in range(1, n+1):
        linha = "" 
        for coluna in range(i):
            linha += f"{i}"
        print (linha)
mostrar_linha(3)