import random
import string
import os
from cryptography.fernet import Fernet

# Gera uma chave para criptografia (faça isso apenas uma vez)
def carregar_ou_gerar_chave():
    if not os.path.exists("chave.key"):
        chave = Fernet.generate_key()
        with open("chave.key", "wb") as key_file:
            key_file.write(chave)
    return open("chave.key", "rb").read()

def gerar_senha(tamanho=12):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(caracteres) for i in range(tamanho))

def salvar_senha_criptografada(senha):
    chave = carregar_ou_gerar_chave()
    f = Fernet(chave)
    senha_bytes = senha.encode()
    senha_cripto = f.encrypt(senha_bytes)
    
    with open("senhas_seguras.txt", "ab") as arquivo:
        arquivo.write(senha_cripto + b"\n")
    print("🔒 Senha criptografada e salva!")

if __name__ == "__main__":
    print("--- 🛡️ Gerador de Senhas Pro ---")
    try:
        qtd = int(input("Tamanho da senha: "))
        nova_senha = gerar_senha(qtd)
        print(f"Senha gerada: {nova_senha}")
        
        if input("Salvar? (s/n): ").lower() == 's':
            salvar_senha_criptografada(nova_senha)
    except Exception as e:
        print(f"Erro: {e}")
