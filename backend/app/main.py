from fastapi import FastAPI

app = FastAPI(title="DocuChat AI")


@app.get("/health")
def health():
    return {"status": "ok"}