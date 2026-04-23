"""
Script para avaliar o risco de sistemas operativos obsoletos.

- Pede ao utilizador o sistema operativo
- Verifica se pertence a uma lista de sistemas obsoletos
- Emite aviso de atualização crítica se necessário
"""

obsolete_systems = ["Windows 7", "Ubuntu 18.04"]

os_name = input("Introduz o sistema operativo do servidor: ")

if os_name in obsolete_systems:
    print("Alerta: sistema obsoleto - atualização crítica imediata necessária")
else:
    print("Sistema dentro dos parâmetros aceitáveis")