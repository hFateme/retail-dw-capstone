import os
import clickhouse_connect
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Retail Analytics API", version="1.0.0")

def get_ch_client():
    return clickhouse_connect.get_client(
        host=os.getenv("CLICKHOUSE_HOST", "clickhouse"),
        port=int(os.getenv("CLICKHOUSE_HTTP_PORT", "8123")),
        username=os.getenv("CLICKHOUSE_USER", "retail_olap"),
        password=os.getenv("CLICKHOUSE_PASSWORD", "change_me_securely"),
        database=os.getenv("CLICKHOUSE_DB", "retail_olap"),
    )

@app.get("/health")
def health():
    try:
        client = get_ch_client()
        client.command("SELECT 1")
        return {"status": "ok", "olap": "clickhouse", "dataset_mode": os.getenv("DATASET_MODE", "dev")}
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"ClickHouse unreachable: {e}")
