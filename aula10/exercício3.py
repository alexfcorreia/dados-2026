def conversao(hora, minutos):
    if hora <12:
        periodo = "A"
    else:
        periodo = "P"
    
    if hora >=13 and hora<24:
        hora_convertida = (hora -12)
    elif hora ==0:
        hora_convertida = (12)
    elif hora >=1 and hora <=12:
        hora_convertida = (hora) 
    return hora_convertida, periodo

def mostrar_horario(hora_convertida, minutos, periodo):
    if periodo =="A":
        print(f"{hora_convertida}:{minutos:02d} A.M.")
    else:
        print(f"{hora_convertida}:{minutos:02d} P.M.")

resposta = "s"
while resposta == "s":
    hora = int(input("Digite a hora: "))
    minutos = int(input("Digite os minutos: "))
    if hora <0 or hora >=24:
        print("Hora inválida.")
    elif minutos <0 or minutos >59:
        print("Minutos inválido.")
    else:
        hora_convertida, periodo = conversao(hora, minutos)
        mostrar_horario(hora_convertida, minutos, periodo)
    resposta = input("Deseja digitar outro horário?(s/n):")


   