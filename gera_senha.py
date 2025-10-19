import random
import string

def gerar_senha(tamanho: int) -> str:
    """
    Gera uma senha aleatória com letras, números e símbolos.

    Parâmetro:
    - tamanho (int): Tamanho desejado da senha

    Retorna:
    - str: Senha gerada
    """
    if tamanho < 4:
        return "A senha deve ter pelo menos 4 caracteres."

    # Conjunto de caracteres: letras, dígitos e símbolos
    caracteres = string.ascii_letters + string.digits + string.punctuation
    senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
    return senha

# Interação com o usuário
try:
    tamanho = int(input("Digite o tamanho desejado para a senha: "))
    senha_gerada = gerar_senha(tamanho)
    print(f"\n🔐 Sua senha segura é:\n{senha_gerada}")
except ValueError:
    print("Por favor, insira um número inteiro válido.")
