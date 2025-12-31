import uvicorn

def main():
    uvicorn.run(
        "kpihx_status.main:app",
        host="0.0.0.0",
        port=9000,
        reload=True
    )