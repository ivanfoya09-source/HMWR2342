from fastapi import FastAPI
from routers.dashboard import router as dashboard_router
from routers.calculator import router as calculator_router
import uvicorn

app = FastAPI(
    title="Homework API",description="API для агрегатора даних та математичного калькулятора",version="1.0.0")

app.include_router(dashboard_router)
app.include_router(calculator_router)


@app.get("/")
def root():
    return {"message": "Homework API працює!"}


if __name__ == "__main__":
    uvicorn.run("main:app",reload=True)