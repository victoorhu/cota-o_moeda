from neo4j import GraphDatabase


driver = GraphDatabase.driver(
    "bolt://localhost:7687",
    auth=("neo4j", "aluno123")
)


def criar_dados_exemplo():

    query = """
    MERGE (i1:Investidor {nome:'João'})
    MERGE (i2:Investidor {nome:'Maria'})
    MERGE (i3:Investidor {nome:'Carlos'})

    MERGE (m1:Moeda {codigo:'USD'})
    MERGE (m2:Moeda {codigo:'EUR'})

    MERGE (i1)-[:ACOMPANHA]->(m1)
    MERGE (i2)-[:ACOMPANHA]->(m2)
    MERGE (i3)-[:ACOMPANHA]->(m1)
    """

    with driver.session() as session:
        session.run(query)


def verificar_investidores(dados):

    criar_dados_exemplo()

    query = """
    MATCH (i:Investidor)-[:ACOMPANHA]->(m:Moeda {codigo:$moeda})
    RETURN i.nome AS nome
    """

    with driver.session() as session:

        for moeda in dados.values():

            resultado = session.run(query, moeda=moeda["code"])

            print(f"\nInvestidores que acompanham {moeda['code']}:")

            encontrou = False

            for registro in resultado:
                print(registro["nome"])
                encontrou = True

            if not encontrou:
                print("Nenhum investidor encontrado")