from redis.cluster import RedisCluster
import time
from datetime import datetime
import openpyxl
import os

EXCEL_FILE = "cluster_health.xlsx"

def init_excel():
    
    if not os.path.exists(EXCEL_FILE):
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "HealthLogs"
        ws.append(["Timestamp", "Status", "Latency (ms)", "Error"])
        wb.save(EXCEL_FILE)
        print("Created Excel file: cluster_health.xlsx")
    else:
        print("Excel file already exists. Appending logs...")

def write_to_excel(timestamp, status, latency, error_msg):
    wb = openpyxl.load_workbook(EXCEL_FILE)
    ws = wb.active
    ws.append([timestamp, status, latency, error_msg])
    wb.save(EXCEL_FILE)


r = RedisCluster(
    host="clustercfg.redis-oos.g0v9i8.aps1.cache.amazonaws.com",
    port=6379,
    ssl=True,
    decode_responses=True,
    skip_full_coverage_check=True
)


def check_cluster():
    init_excel()
    print("Starting cluster monitor... logging to cluster_health.xlsx")

    while True:
        try:
            print("Sending ping...")
            start = time.time()
            pong = r.ping()
            latency = round((time.time() - start) * 200, 2)

            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            print(f"{timestamp} | UP | PING={pong} | Latency: {latency} ms")

            write_to_excel(timestamp, "UP", latency, "")

        except Exception as e:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
       
            write_to_excel(timestamp, "DOWN", "", str(e))

        time.sleep(1)


if __name__ == "__main__":
    check_cluster()
