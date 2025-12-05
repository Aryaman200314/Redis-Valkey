from redis.cluster import RedisCluster
from dotenv import load_dotenv
import os
import time
import random
from datetime import datetime

# Load env variables
load_dotenv()
REDIS_HOST = os.getenv("REDIS_HOST")
REDIS_PORT = int(os.getenv("REDIS_PORT"))

# Connect to Redis Cluster (TLS + cluster mode)
r = RedisCluster(
    host=REDIS_HOST,
    port=REDIS_PORT,
    ssl=True,
    decode_responses=True,
    skip_full_coverage_check=True
)

LOG_FILE = "upgrade_keys.log"

# Write inserted keys to a file so we can verify them after upgrade
def log_key(key, value):
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.now()} | {key} = {value}\n")

def main():
    print("🚀 Starting LIVE key writer for upgrade testing...")
    print(f"Connected to Redis cluster at {REDIS_HOST}:{REDIS_PORT}")
    print("Keys will be inserted with prefix: upgrade_live:*")
    print(f"Keys will be logged into: {LOG_FILE}\n")

    while True:
        try:
            # Create a unique key for upgrade testing
            rand_id = random.randint(100000, 999999)
            key = f"upgrade_live:{rand_id}"

            # Value includes timestamp for easy tracking
            value = f"inserted_during_upgrade_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

            # Insert into Redis
            r.set(key, value)

            print(f"INSERTED: {key} = {value}")
            log_key(key, value)

            time.sleep(0.2)  # Writes 5 keys/second (adjustable)

        except Exception as e:
            print(f"ERROR inserting key: {e}")
            time.sleep(1)

if __name__ == "__main__":
    main()
