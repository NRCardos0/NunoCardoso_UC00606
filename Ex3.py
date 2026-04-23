"""
Script para identificar portos de rede críticos.

- Pede um número de porto ao utilizador
- Valida se está entre 0 e 65535 (Zero Trust)
- Identifica portos conhecidos usando match-case
"""

port = int(input("Introduz o número do porto: "))

if port < 0 or port > 65535:
    print("Erro: valor inválido (porto fora do intervalo permitido).")

else:
    match port:
        case 22:
            print("Porto 22 - SSH")
        case 80:
            print("Porto 80 - HTTP")
        case 443:
            print("Porto 443 - HTTPS")
        case 3389:
            print("Porto 3389 - RDP")
        case _:
            print("Porto Não Monitorizado")