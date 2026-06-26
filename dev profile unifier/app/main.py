from fastapi import FastAPI

app = FastAPI(title="Dev Profile Unifier")

@app.get("/health")
def health():
    return {"status": "ok"}
