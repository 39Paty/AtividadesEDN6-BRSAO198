import requests
from datetime import datetime

def consultar_cotacao(moeda: str):
    """
    Consulta a cotação de uma moeda em relação ao Real (BRL) usando a API AwesomeAPI.
    Exibe valor atual, máxima, mínima e data/hora da última atualização.
    """
    url = f"https://economia.awesomeapi.com.br/json/last/{moeda}-BRL"

    try:
        resposta = requests.get(url)
        resposta.raise_for_status()
        dados = resposta.json()

        chave = f"{moeda}BRL"
        if chave not in dados:
            print("Moeda não encontrada. Verifique o código da moeda (ex: USD, EUR, BTC).")
            return

        info = dados[chave]
        nome = info.get("name", "Desconhecido")
        valor = float(info.get("bid", 0))
        maxima = float(info.get("high", 0))
        minima = float(info.get("low", 0))
        atualizacao = datetime.fromtimestamp(int(info.get("timestamp", 0)))

        print(f"Cotação de {nome}")
        print(f"Valor atual: R$ {valor:.2f}")
        print(f"Máxima do dia: R$ {maxima:.2f}")
        print(f"Mínima do dia: R$ {minima:.2f}")
        print(f"Última atualização: {atualizacao.strftime('%d/%m/%Y %H:%M:%S')}")

    except requests.exceptions.RequestException as erro:
        print("Erro ao conectar à API.")
        print(f"Detalhes: {erro}")

# Interação com o usuário
moeda = input("Digite o código da moeda que deseja consultar (ex: USD, EUR, BTC): ").upper()
consultar_cotacao(moeda)
