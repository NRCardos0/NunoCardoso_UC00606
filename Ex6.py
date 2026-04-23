"""
Script para calcular o volume total de pacotes de dados recebidos.

- Executa um ciclo de 5 iterações
- Pede o tamanho de cada pacote
- Ignora valores inválidos (<= 0)
- Calcula o total e a média dos pacotes válidos
"""

total = 0
count = 0

for i in range(5):
    packet_size = float(input("Introduz o tamanho do pacote: "))

    if packet_size <= 0:
        print("Erro: valor inválido (ignorado).")
    else:
        total += packet_size
        count += 1

if count > 0:
    average = total / count
else:
    average = 0

print("Total de dados válidos:", total)
print("Média por pacote:", average)