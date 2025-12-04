from redis.cluster import RedisCluster
import time 
import random

# Connect cluster-aware with TLS
r = RedisCluster(
    host="clustercfg.redis-oos.g0v9i8.aps1.cache.amazonaws.com",
    port=6379,
    ssl=True,
    decode_responses=True,
    skip_full_coverage_check=True
)

def simulate_load():
    print("Starting traffic generator...")
    while True:
        try:
            key = f"user:{random.randint(1,100000)}"
            value = f"value-{random.randint(1,1000000)}"

            r.set(key, value)
            print(f"SET {key} = {value}")

            result = r.get(key)
            print(f"GET {key} = {result}")

            time.sleep(0.5)  # slow to show prints

        except Exception as e:
            print(f"Error: {e}")
            time.sleep(1)

if __name__ == "__main__":
    simulate_load()
