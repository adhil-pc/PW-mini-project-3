import os
import httpx
from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI(title="Ollama API")

OLLAMA_BASE_URL=os.getenv("OLLAMA_BASE_URL","http://localhost:11434")
OLLAMA_MODEL=os.getenv("OLLAMA_MODEL","llama3.2")

class PromptRequest(BaseModel):
    prompt: str
    model: str = DEFAULT_MODEL

#Creating routers using fastapi
@app.get('/')
def home():
    return {
        'message':'Ollama API is running',
        'endpoints':{
            'health':'/health',
            'models':'/models',
            'generate':'/generate'
        }
    }

@app.get("/health")
async def health():
    try:
        async with httpx.AsyncClient() as Client:
            #Creating Client using Asyncclient and then estabilish a connection
            """ AsyncClient lets your app send request to websites or AI models without freezing 
                up and waiting around, so app can help lots of people at the exact same time
            """
            """ for example my app is used by 3 different people and they want different information
                which got from 3 different resources so my app send request to 3 different resources
                at the same time."""
            response= await Client.get(f"{OLLAMA_BASE_URL}/api/tags")

        return {
            "status":"healthy",
            "models":response.json()["models"]
        }
    except Exception as e:
        return{
            "status":"unhealthy",
            "error":str(e)
        }

"""async => Asynchoronous means your program can start a slow task and move onto do other work ,
    while waiting for that slow task to finish, rather than freezing and doing nothing.

    sync => Synchoronous where tasks run strictly one after another -- nothing else can happen 
    until the current task completley finishes.
"""

@app.get('/models')
async def models():
    async with httpx.AsyncClient() as Client:
        response= await Client.get(f"{OLLAMA_BASE_URL}/api/tags")
    return response.json()


@app.post("/generate")
async def generate(request: PromptRequest):
    payload={
        "model":request.model,# Which AI model Ollama should run (e.g., "llama3")
        "prompt":request.prompt,# Which AI model Ollama should run (e.g., "llama3")
        "stream":False # Tells Ollama to send the whole answer at once instead of word-by-word
    }
    async with httpx.AsyncClient(timeout=120) as Client:
        respones= await Client.post(f"{OLLAMA_BASE_URL}/api/generate",
                          json=payload)
    return respones.json()
    
""" When your FASTAPI sends a POST request to ollama({OLLAMA_BASE_URL}/api/generate) 
    the URL tells the internet were to go (the address on the envelope), and the 
    payload is the message inside telling ollama what to do.
"""