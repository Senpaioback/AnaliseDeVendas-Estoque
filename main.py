from dados import vendas_loja

print("Dados Importado com sucesso")
print(f"Quantos itens existem: {len(vendas_loja)}")
#Vamos agora calcucular o faturamento de vendas dos produtos.

total_faturamento = 0
maior_qtd = 0
produto_mais_vendido = ""
produto_mais_caro = ""
maior_preco = 0

for item in vendas_loja:
    total_faturamento = total_faturamento + (item["quantidade"] * item["preco"])

    if item["quantidade"] > maior_qtd:
        maior_qtd = item["quantidade"]
        produto_mais_vendido = item["produto"]

    if item["preco"] > maior_preco:
        maior_preco = item["preco"]
        produto_mais_caro = item["produto"]

print(f"O faturamento total é: R$ {total_faturamento:.2f}")
print(f"O produto mais vendido foi: {produto_mais_vendido} com {maior_qtd} unidades vendidas!")
print(f"O produto mais caro é {produto_mais_caro} com maior preço: R$ {maior_preco}")



# Legal saber que o Mousepad é o mais vendido. Mas agora eu quero saber qual é o produto MAIS CARO da nossa loja para eu colocar na vitrine!


pass