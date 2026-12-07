try:
    temp = int(input("Digite a temperatura: "))
    if temp < -50 or temp >60:
        if temp <-50:
            print ("Temperatura abaixo de -50°C")
        elif temp >60:
            print ("Temperatura acima de 60°C")
            
        raise ValueError ("Digite uma temperatura válida (entre -50°C e 60°C)")

    print (f"Temperatura: {temp}°C")
    print ("temperatura válida")
except ValueError as erro :
    if "invalid literal for int()" in str(erro):
        print ("temperatura deve ser número")
    else:
        print ("Erro:", erro)