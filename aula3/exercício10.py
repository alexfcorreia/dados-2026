peso = float(input("Digite o seu peso:"))
altura = float(input("Digite a sua altua:"))

imc = (peso / (altura **2))

match imc:
    case _ if imc < 18.5:
        classificacao= "Abaixo do peso normal"
    case _ if imc < 25:
        classificacao= "Peso normal"
    case _ if imc < 30:
        classificacao= "Excesso de peso"
    case _ if imc < 35:
        classificacao= "Obesidade classe I"
    case _ if imc < 40:
        classificacao= "Obesidade classe II"
    case _:
        classificacao= "Obesidade classe III"

print(f"Peso:{peso}Kg.\n Altura:{altura}m.\n IMC:{imc:.2f}\n Classificação:{classificacao}.")



