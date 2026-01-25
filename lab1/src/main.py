from fastapi import FastAPI, HTTPException

app = FastAPI()


@app.get("/health")
def health() -> dict:
    return {"status": "healthy"}


@app.get("/hello")
def hello(name: str) -> dict:
    return {"message": f"Hello {name}"}


@app.get("/")
def root() -> None:
    raise HTTPException(status_code=404, detail="Not Found")