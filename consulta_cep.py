import requests

def consultar_cep(cep: str):
    """
    Consulta informações de um CEP na API ViaCEP.
    Retorna logradouro, bairro, cidade e estado.
    Em caso de erro, exibe mensagem de falha.
    """
    url = f"https://viacep.com.br/ws/{cep}/json/"

    try:
        resposta = requests.get(url)
        resposta.raise_for_status()
        dados = resposta.json()

        if "erro" in dados:
            print("CEP não encontrado. Verifique se digitou corretamente.")
            return

        logradouro = dados.get("logradouro", "Não disponível")
        bairro = dados.get("bairro", "Não disponível")
        cidade = dados.get("localidade", "Não disponível")
        estado = dados.get("uf", "Não disponível")

        print(f"Logradouro: {logradouro}")
        print(f"Bairro: {bairro}")
        print(f"Cidade: {cidade}")
        print(f"Estado: {estado}")

    except requests.exceptions.RequestException as erro:
        print("Falha na conexão com a API.")
        print(f"Detalhes do erro: {erro}")

# Interação com o usuário
cep_digitado = input("Digite o CEP (somente números): ")
consultar_cep(cep_digitado)
