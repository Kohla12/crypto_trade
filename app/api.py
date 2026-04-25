from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "running"}

@app.get("/price")
def price():
    return {"price": 65000}

@app.get("/signal")
def signal():
    return {"signal": "BUY"}