candidato_x = 0
candidato_y = 0
branco = 0
nulo = 0

voto = -1
while (voto !=0):
    voto = int(input(f"Vote 1 para x, 2 para y e 3 para branco, 0 para encerrar. Digite o seu voto:"))
    if voto ==1:
        candidato_x += 1
    elif voto ==2:
        candidato_y +=1
    elif voto ==3:
        branco +=1
    elif voto !=0:
        nulo +=1
print ("Votação encerrada.")
total = candidato_x + candidato_y + branco + nulo
print (f"Total de votos:{total}")
print (f"Percentual candidato_x:{candidato_x / total * 100}")
print (f"Percentual candidato_y:{candidato_y / total * 100}")
print (f"Percentual branco:{branco / total * 100}")
print (f"Percentual nulo:{nulo / total * 100}")
