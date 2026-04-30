peso_maximo = int(input())

itens = {1:{"peso": 5, "valor": 24}, 2:{"peso": 3, "valor": 20}}

for item in itens.values():
    item["razao"] = item["valor"]/item["peso"]


#ub = valor_atual + (peso_maximo - peso_atual) * (peso_proximo - valor_proximo)

#Primeiro nó
nodes = {0: {"peso_atual": 0, "valor_atual": 0, "ub": peso_maximo * itens[1]["peso"]}}

print(nodes)