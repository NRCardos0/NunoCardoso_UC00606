"""
Script para processar 35 pacotes de rede e aplicar regras de filtragem.

- Itera de 1 a 35 (identificador dos pacotes)
- Múltiplos de 3 → Pacote Permitido
- Múltiplos de 5 → Pacote Rejeitado (Drop)
- Múltiplos de ambos → ALERTA DE SEGURANÇA
"""

for packet_id in range(1, 36):

    if packet_id % 3 == 0 and packet_id % 5 == 0:
        print(packet_id, "ALERTA DE SEGURANÇA: Tráfego Anómalo")

    elif packet_id % 3 == 0:
        print(packet_id, "Pacote Permitido")

    elif packet_id % 5 == 0:
        print(packet_id, "Pacote Rejeitado (Drop)")