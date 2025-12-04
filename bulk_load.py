import redis
import random
import string
from tqdm import tqdm
from redis.cluster import RedisCluster

r = RedisCluster(
    host="clustercfg.redis-oos.g0v9i8.aps1.cache.amazonaws.com",
    port=6379,
    ssl=True,
    decode_responses=True,
    skip_full_coverage_check=True
)


def random_string(n=50):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=n))

def bulk_insert(count=200000):
    print(f"Inserting {count} keys...")
    for i in tqdm(range(count)):
        key = f"key:{i}"
        value = random_string(200)
        r.set(key, value)

if __name__ == "__main__":
    bulk_insert(200000)
