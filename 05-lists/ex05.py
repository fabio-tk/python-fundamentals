precos = [3050, 3120, 2980, 3010, 3200, 3150, 3275]
dias = len(precos)   # 7 preços -> 6 dias de variação

variacoes = []
cont_alta = 0
cont_baixa = 0

for i in range (1, dias):  # 6 dias de variação, 6 iterações. Início i = 1

    print(f"=== Dia {i+1} ===")
    preco_ontem = precos[i-1]
    print(f"Preço de ontem: ${preco_ontem:,.2f}")

    preco_hoje = precos[i]
    print(f"Preço de hoje: ${preco_hoje:,.2f}")

    variacao = ((preco_hoje - preco_ontem) / preco_ontem * 100)
    print(f"Variação: {variacao:+,.2f}%\n")

    if variacao > 0:
        cont_alta += 1
    elif variacao < 0:
        cont_baixa += 1

    variacoes.append(variacao)

print("Lista de variações: ")
for v in variacoes:
    print(f"{v:+.2f}%", end="  ") # Formatando a lista para mostrar com 2 decimais.
print("\n")

maior_queda = min(variacoes)
dia_queda = variacoes.index(maior_queda) + 2 # Índice 0 = dia 2 na lista de variações.
print(f"Maior queda: {maior_queda:,.2f}% no dia {dia_queda}")

maior_alta = max(variacoes)
dia_alta = variacoes.index(maior_alta) + 2
print(f"Maior alta: {maior_alta:+,.2f}% no dia {dia_alta}")


print(f"Média de variação: {sum(variacoes)/(dias-1):+,.2f}%\n")

print(f"Dias de alta: {cont_alta}")
print(f"Dias de baixa: {cont_baixa}")


