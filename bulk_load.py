import redis
import random
import string
from tqdm import tqdm
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
REDIS_HOST = os.getenv("REDIS_HOST")
REDIS_PORT = int(os.getenv("REDIS_PORT"))

# Connect to Redis OSS (Cluster Mode Disabled)
r = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    ssl=True,
    decode_responses=True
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
