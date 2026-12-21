precos = [3050, 3120, 2980, 3010, 3200, 3150, 3275] # Preços ETH em 7 dias

print(len(precos)) # Quantos preços?
print(precos[0]) # Primeiro
print(precos[-1]) # Último
print(precos[:3]) # 3 primeiros
print(precos[-3:]) # 3 últimos

print()
precos.append(3400)
print(precos[-1]) # Último
print(precos[:3]) # 3 primeiros. Do começo até antes do índice 3
print(precos[-3:]) # 3 últimos / Equivalente a precos[-3:len(precos)] porém não utilizado.

print(sum(precos))
print(max(precos))