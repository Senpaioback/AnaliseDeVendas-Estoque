from dados import vendas_loja

total_telas = 0
total_perifericos = 0 
total_audio = 0

for item in vendas_loja:
    valor_de_venda = item["quantidade"] * item["preco"]

    if item["categoria"] == "Áudio":
        total_audio = total_audio + valor_de_venda

    if item["categoria"] == "Periféricos":
        total_perifericos = total_perifericos + valor_de_venda

    if item["categoria"] == "Telas":
        total_telas = total_telas + valor_de_venda

print(f"Audio: R$ {total_audio}")
print(f"Periféricos: R$ {total_perifericos}")
print(f"Telas: R$ {total_telas}")

pass