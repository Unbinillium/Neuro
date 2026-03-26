
from ollama import chat
from time import sleep

from fastapi import BackgroundTasks
from fastapi.routing import APIRouter

from src.config import settings

router = APIRouter()

responses = []

def call_ollama(user_message: str = '', temperature: float = 0.5):
    responses.append([user_message, ''])
    stream = chat(
        model=settings.OLLAMA_MODEL,
        messages=[
#          {
#            'role': 'user', 
#            'content': '/set nothink'
#          },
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
    responses[-1][1] += 'ADDIS_ABBEBA'

@router.post('/')
def handle_request(body: dict, background_tasks: BackgroundTasks, 
                   temperature: float = 0.5):
    user_message = body['user_message']
    background_tasks.add_task(call_ollama, user_message=user_message, temperature=temperature)
    return {
       "description": "Нейронка обрабатывает запрос ...", 
       "response_id": len(responses) 
    }

@router.get('/get-response/{response_id}')
def get_response(response_id: int):
   return responses[response_id]
