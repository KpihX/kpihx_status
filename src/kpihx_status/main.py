import time
import psutil
from fastapi import FastAPI

app = FastAPI(title="kpihx-status", version="0.1.0")
START_TIME = time.time()

@app.get("/health")
def health():
    return {"status": "ok", "uptime_seconds": int(time.time() - START_TIME)}

@app.get("/metrics")
def metrics():
    cpu = psutil.cpu_percent(interval=0.5)
    mem = psutil.virtual_memory()
    return {
        "cpu_percent": cpu,
        "memory_percent": mem.percent,
        "memory_used_mb": int(mem.used / (1024 * 1024)),
        "memory_total_mb": int(mem.total / (1024 * 1024)),
        "uptime_seconds": int(time.time() - START_TIME),
    }
