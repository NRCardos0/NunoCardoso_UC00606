"""
Script para classificar a quantidade de dados exfiltrados.

- Pede a quantidade de dados em GB
- Verifica se o valor é válido (>= 0)
- Classifica o nível de alerta:
    até 5 GB → sem alerta
    5 a 50 GB → Alerta Laranja
    acima de 50 GB → Alerta Vermelho
"""

user_input = input("Introduz a quantidade de dados exfiltrados (GB): ")
data_gb = float(user_input)

if data_gb < 0:
    print("Erro: valor inválido (não pode ser negativo).")

elif data_gb <= 5:
    print("Sem alerta")

elif data_gb <= 50:
    print("Alerta Laranja")

else:
    print("Alerta Vermelho - Isolar máquina imediatamente")