from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "OK"}

@app.head("/")
async def root_head():
    return {"message": "OK"}
