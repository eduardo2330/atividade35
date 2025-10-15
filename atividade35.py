# O usuário informa sua categoria de cliente (bronze, prata, ouro, diamante) e o valor da compra.
# Bronze: sem desconto
# Prata: 5%
# Ouro: 10%
# Diamante: 15%
# Calcule e mostre o valor final com desconto.

nome = str(input("digite seu nome: "))
compra = float(input("digite o valor da sua compra: "))
categoria = str(input("digite sua categoria de cliente:"))

if categoria == "bronze" :
    print(f"o valor da sua compra é {compra}")
elif categoria == "prata" :
    total_prata = compra - (compra * 10/100)
    print(f"o valor da sua compra é {total_prata: .2f}")

elif categoria == "ouro" :
    total_ouro = compra - (compra * 10/100)
    print(f"o valor da sua compra é {total_ouro: .2f}")

elif categoria == "diamante" :
    total_diamante = compra - (compra * 10/100)
    print(f"o valor da sua compra é{total_diamante: .2f} ")

else:
    print("algo deu errado")