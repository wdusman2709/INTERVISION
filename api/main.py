try:
    from fastapi import FastAPI
except ImportError as exc:
    raise RuntimeError("Install optional API dependencies with: pip install -r requirements-api.txt") from exc
app=FastAPI(title="INTERVISION API",version="1.0.0")
@app.get("/health")
def health(): return {"status":"ok","service":"intervision-api"}
