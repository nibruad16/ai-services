from fastapi import FastAPI

app = FastAPI(title= "SERAS AI Classification Service", version="0.0.1")

@app.get("/")
def api_check():
    return {
        "status": "ok",
        "message": "Hello World"
        }


