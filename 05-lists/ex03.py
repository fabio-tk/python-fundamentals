precos = []

print("Digite os preços para adicioná-los à lista.\n"
    "Ou digite 'fim' para encerrar.\n")

while True:

    texto = input("Preço: ").strip().upper()
    if texto == "FIM":
        print("Encerrando.\n")
        break

    if not texto.replace(".", "", 1).isdigit():
        print("Valor inválido: digite um número maior que zero (ex.: 200 ou 200.50).")
        continue

    preco = float(texto)
    if preco <= 0:
        print("Digite um valor maior que zero para o preço.")
        continue

    precos.append(preco)

quantidade = len(precos)

if quantidade == 0:
    print("Nenhum preço foi registrado.")
else:
    media = sum(precos) / quantidade

    print(f"Número de preços registrados:      {quantidade}")
    print(f"Soma dos preços registrados:       ${sum(precos):,.2f}")
    print(f"Maior preço registrado:            ${max(precos):,.2f}")
    print(f"Menor preço registrado:            ${min(precos):,.2f}")
    print(f"\nMédia para os {quantidade} preços: ${media:,.2f}")