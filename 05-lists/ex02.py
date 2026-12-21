watchlist = ["SOL", "BTC", "ADA"]
print(watchlist)

watchlist.append("ETH")
watchlist.append("BNB")
# .append() pede 1 argumento por vez
# Para acrescentar 2 argumentos poderia usar:
# watchlist.extend(["ETH", "BNB"])
# Também é possível acrescenter uma lista dentro de outra
# watchlist.append(["ETH", "BNB"]) -> Cuidado: seria considerado 1 único item adicionado.

print(watchlist)

watchlist[2] = "XRP"
print(watchlist)

watchlist.sort()
print(watchlist)
