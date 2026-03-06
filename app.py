# import requests

# from codigo_redis import buscar_cache, salvar_cache
# from codigo_mongodb import salvar_mongodb
# from codigo_cassandra import salvar_cassandra
# from codigo_neo4j import verificar_investidores


# URL = "https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL"


# def obter_cotacoes():

#     dados_cache = buscar_cache()

#     if dados_cache:
#         print("CACHE HIT - Dados vindos do Redis")
#         dados = dados_cache

#     else:
#         print("CACHE MISS - Buscando dados da API")

#         response = requests.get(URL)
#         dados = response.json()

        
#         salvar_cache(dados)

#     return dados


# def main():

#     dados = obter_cotacoes()

    
#     salvar_mongodb(dados)

    
#     salvar_cassandra(dados)

    
#     verificar_investidores(dados)


# if __name__ == "__main__":
#     main()


import requests
import time

from codigo_redis import buscar_cache, salvar_cache
from codigo_mongodb import salvar_mongodb
from codigo_cassandra import salvar_cassandra
from codigo_neo4j import verificar_investidores

URL = "https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL"

def obter_cotacoes():


    try:
        
        dados_cache = buscar_cache()

        if dados_cache:
            print("CACHE HIT - Dados vindos do Redis")
            return dados_cache

        else:
            print("CACHE MISS - Buscando dados da API")

            response = requests.get(URL)
            response.raise_for_status()

            dados = response.json()

            salvar_cache(dados)

            return dados

    except Exception as e:
        print("Erro ao obter cotações:", e)
        return None


def main():

    dados = obter_cotacoes()

    if not dados:
        print("Não foi possível obter dados.")
        return

    
    try:
        salvar_mongodb(dados)
    except Exception as e:
        print("Erro ao salvar no MongoDB:", e)

    
    try:
        salvar_cassandra(dados)
    except Exception as e:
        print("Erro ao salvar no Cassandra:", e)

    
    try:
        verificar_investidores(dados)
    except Exception as e:
        print("Erro no Neo4j:", e)


if __name__ == "__main__":

    
    while True:
        main()

        print("\nAguardando 30 segundos para nova coleta...\n")

        time.sleep(30)
    
