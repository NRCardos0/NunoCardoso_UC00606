"""
Script de autenticação com limite de tentativas.

- Define uma password correta
- Permite até 3 tentativas
- Valida se a password tem pelo menos 8 caracteres (Zero Trust)
- Bloqueia após 3 falhas
"""

import os

correct_password = os.getenv("APP_PASSWORD", "")
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    user_password = input("Introduz a password: ")

    if len(user_password) < 8:
        print("Erro: password inválida (mínimo 8 caracteres).")
    
    elif user_password == correct_password:
        print("Acesso concedido")
        break
    
    else:
        print("Password incorreta")

    attempts += 1

if attempts == max_attempts:
    print("IP BLOQUEADO")