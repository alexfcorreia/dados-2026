valor_pago = float(input("Digite o valor do pagamento: R$"))
preco_da_gasolina = float(input("Digite o valor pago por litro da gasolina: R$"))
litros_abastecido = (valor_pago / preco_da_gasolina)
print(f"A quantidade de litros de gasolina abastecido foi de:{litros_abastecido:.2f} l")
