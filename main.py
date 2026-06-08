from fastapi import FastAPI
from api import router as api_router
from rest import router as rest_router
from applifespan import lifespan

app = FastAPI(lifespan=lifespan)

app.include_router(api_router, prefix="/api/v1")
app.include_router(rest_router)

@app.get("/health")
def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)