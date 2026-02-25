valor = float(input("Qual o valor da casa? "))
salario = float(input("Qual sua remuneração mensal? "))
anos = int(input("Quantos anos de financiamento? "))

prestacao = valor / (anos * 12)

if prestacao > (salario * 30 / 100):
    print("Negado! Empréstimo maior que a renda")
else:
    print("Aprovado! Empréstimo compatível com a renda")
    
print("Para financiar uma imóvel de R${:.2f} em {} anos a prestação será de R${:.2f}" .format(valor, anos, prestacao))
