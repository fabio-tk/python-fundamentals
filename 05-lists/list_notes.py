moedas = ["BTC", "ETH", "SOL", "ADA", "BNB"]
#           0      1      2      3     4       Índice (começa em 0)
#          -5     -4     -3     -2    -1  Índice negativo (conta do final)

for moeda in moedas:
    print(moeda)

for i in range (len(moedas)):
    print(i, moedas[i])

print(moedas[1:3])


print(moedas.sort()) # Mostra None, mas a lista FOI ordenada.
print(moedas[-1])    # Por isso SOL se tornou o último elemento da lista.
print(sorted(moedas))

numeros = [3, 1, 2]
print(sorted(numeros)) # Mostra NOVA lista ordenada [1, 2, 3]. Original se mantém intacta.
print(numeros) # Mostra lista original [3, 1, 2].
numeros.sort() # Ordena a lista original para [1, 2, 3], apagando a ordem original.
print(numeros) # Mostra a lista original ordenada [1, 2, 3].