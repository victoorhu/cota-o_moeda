import redis
import json

redis_client = redis.Redis(host="localhost", port=6379, decode_responses=True)

CACHE_KEY = "cotacoes"
TTL = 60


def buscar_cache():

    cache = redis_client.get(CACHE_KEY)

    if cache:
        print("Cache Hit (Redis)")
        return json.loads(cache)

    return None


def salvar_cache(dados):

    redis_client.setex(CACHE_KEY, TTL, json.dumps(dados))

    print("Dados salvos no Redis")