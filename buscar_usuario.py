import requests

def buscar_usuario():
    """
    Acessa a API Random User para buscar um usuário fictício aleatório.
    Exibe nome completo, e-mail e país. Em caso de erro, mostra mensagem de falha.
    """
    url = "https://randomuser.me/api/"

    try:
        resposta = requests.get(url)
        resposta.raise_for_status()  # Lança erro para códigos de status HTTP ruins

        dados = resposta.json()
        usuario = dados['results'][0]

        nome = f"{usuario['name']['first']} {usuario['name']['last']}"
        email = usuario['email']
        pais = usuario['location']['country']

        print(f"Nome: {nome}")
        print(f"E-mail: {email}")
        print(f"País: {pais}")

    except requests.exceptions.RequestException as erro:
        print("Falha ao conectar à API. Verifique sua conexão com a internet.")
        print(f"Detalhes do erro: {erro}")

# Executa a função
buscar_usuario()

#Usei a biblioteca requests para acessar a API. https://randomuser.me/api/"