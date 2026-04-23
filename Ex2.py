"""
Script para gerir acessos de utilizador com base no tipo de conta e idade da password.

- Pede o tipo de conta (admin ou user)
- Valida se o tipo é válido (Zero Trust)
- Pede a idade da password em dias
- Verifica se a password ainda é válida ou precisa de ser alterada
"""

account_type = input("Introduz o tipo de conta (admin/user): ")
password_age = int(input("Introduz a idade da password (em dias): "))

if account_type != "admin" and account_type != "user":
    print("Erro: tentativa de manipulação detetada.")

elif (account_type == "admin" and password_age <= 30) or (account_type == "user" and password_age <= 90):
    print("Password Válida")

else:
    print("Exige Alteração Imediata")