import uvicorn
import ollama
from fastapi import FastAPI
from src.routers import router
from src.routers_web import router_web
from src.config import settings

app = FastAPI(docs_url=settings.BASE_ROUTE + '/docs')

ollama.create(model=settings.OLLAMA_MODEL, 
              from_=settings.BASE_OLLAMA_MODEL, 
              system=settings.OLLAMA_MODEL_CONTEXT)

app.include_router(router, prefix="/ollama")
app.include_router(router_web, prefix="/CSV")

if __name__ == '__main__':
    uvicorn.run(
        'main:app',
        host='localhost',
        port=8000,
        reload=True,
    )

