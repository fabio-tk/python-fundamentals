precos = [3050, 3120, 2980, 3010, 3200, 3150, 3275]

precos_crescente = sorted(precos)
precos_decrescente = sorted(precos, reverse=True)

print(f"Top 3 maiores preços: {precos_decrescente[0:3]}")
print(f"Top 3 menores preços: {precos_crescente[0:3]}")
print(f"Preço do dia 1: {precos[0]}")

