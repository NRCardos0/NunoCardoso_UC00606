"""
Script para validar a integridade de um identificador de badge.

- Recebe o identificador como string
- Verifica se não está vazio e contém apenas dígitos
- Soma apenas os dígitos pares
- Se a soma for > 10 → credencial válida
"""

badge_id = input("Introduz o identificador da badge: ")

if badge_id == "" or not badge_id.isdigit():
    print("Erro: identificador inválido.")

else:
    even_sum = 0

    for digit in badge_id:
        number = int(digit)

        if number % 2 == 0:
            even_sum += number

    if even_sum > 10:
        print("Credencial Válida")
    else:
        print("Credencial Inválida")