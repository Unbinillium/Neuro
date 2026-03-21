from fastapi.routing import APIRouter
from fastapi.responses import FileResponse

from src.config import settings

router_web = APIRouter()

responses = ''


@router_web.get('/upload')
def get_response():
    return FileResponse(
        path="src/index.html",
        media_type="text/html",
        headers={"Content-Type": "text/html; charset=utf-8"}
    )
    # with open('src/index.html', 'r') as f:
    #     return f.read()
