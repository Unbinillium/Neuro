
from ollama import chat

from fastapi.routing import APIRouter

from src.config import settings

router = APIRouter()

responses = []

@router.get('/')
def handle_request(user_message: str = '', temperature: float = 0.5):
    responses.append([user_message, ''])
    stream = chat(
        model=settings.OLLAMA_MODEL,
        messages=[
          {
            'role': 'user', 
            'content': '/set nothink'
          },
          {
            'role': 'user',  # возможно тупит из--за нес
            'content': f'/set parameter temperature {temperature}'
          },
          {
            'role': 'user', 
            'content': user_message
          }
        ],
        stream=True,
    )
    for chunk in stream:
      print(chunk['message']['content'], end='', flush=True)
      responses[-1][1] += chunk['message']['content']
      print(responses)
    # return output
