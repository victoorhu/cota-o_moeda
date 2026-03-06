from cassandra.cluster import Cluster
from datetime import datetime


cluster = Cluster(["127.0.0.1"])
session = cluster.connect()


session.execute("""
CREATE KEYSPACE IF NOT EXISTS fintech
WITH replication = {'class': 'SimpleStrategy', 'replication_factor': 1}
""")


session.set_keyspace("fintech")


session.execute("""
CREATE TABLE IF NOT EXISTS historico_precos (
    moeda text,
    data_coleta timestamp,
    valor double,
    variacao double,
    PRIMARY KEY (moeda, data_coleta)
) WITH CLUSTERING ORDER BY (data_coleta DESC)
""")

def salvar_cassandra(dados):

    for moeda in dados.values():

        session.execute("""
        INSERT INTO historico_precos (moeda,data_coleta,valor,variacao)
        VALUES (%s,%s,%s,%s)
        """, (
            moeda["code"],
            datetime.now(),
            float(moeda["bid"]),
            float(moeda["pctChange"])
        ))

    print("Dados salvos no Cassandra")