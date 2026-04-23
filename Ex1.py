# Criar um script que peça ao utilizador para introduzir a pontuação CVSS de uma
# vulnerabilidade recém-descoberta. Aplicando o princípio de Zero Trust, antes de classificar a
# ameaça, o programa deve verificar se o valor introduzido está efetivamente entre 0.0 e 10.0,
# rejeitando a entrada e emitindo um erro caso seja inválida. Estando validado o parâmetro,
# utilize a estrutura if/elif/else para imprimir a severidade: "Baixa" (0.0 a 3.9), "Média" (4.0 a
# 6.9), "Alta" (7.0 a 8.9) ou "Crítica" (9.0 a 10.0).

"""
Script para classificar a severidade de uma vulnerabilidade com base na pontuação CVSS.

- Pede um valor ao utilizador
- Verifica se está entre 0.0 e 10.0
- Classifica a severidade
"""

user_input = input("Introduz um valor de score CVSS (0.0 to 10.0): ")
score = float(user_input)


if score < 0.0 or score > 10.0:
    print("Erro: valor inválido (deve ser entre 0.0 e 10.0).")
elif score <= 3.9:
    print("Severidade: Baixa")
elif score <= 6.9:
    print("Severidade: Média")
elif score <= 8.9:
    print("Severidade: Alta")
else:
    print("Severidade: Crítica")