from redis.cluster import RedisCluster
import time 
import random
from dotenv import load_dotenv
import os

load_dotenv()

REDIS_HOST=os.getenv("REDIS_HOST")
REDIS_PORT= int(os.getenv("REDIS_PORT"))
# Connect cluster-aware with TLS
r = RedisCluster(
    host=REDIS_HOST,
    port=REDIS_PORT,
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
