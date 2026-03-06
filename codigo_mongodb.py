from pymongo import MongoClient
from datetime import datetime

client = MongoClient("mongodb://localhost:27017/")

db = client["fintech"]

colecao = db["cotacoes"]


def salvar_mongodb(dados):

    for moeda in dados.values():

        documento = {
            "moeda": moeda["code"],
            "valor": float(moeda["bid"]),
            "variacao": float(moeda["varBid"]),
            "data_coleta": datetime.now()
        }

        colecao.insert_one(documento)

    print("Dados salvos no MongoDB")