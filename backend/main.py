from uuid import UUID, uuid4
from datetime import datetime, timezone
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
from .other import convert_base64 as cb

import configparser
import os
from openai import OpenAI
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

import logging
import sys
import time

# Custom Formatter to output JSON to stdout
class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_record = {
            "timestamp": datetime.fromtimestamp(record.created).isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
            "module": record.module,
        }
        # Merge extra context if provided
        if hasattr(record, "extra_context"):
            log_record.update(record.extra_context)
        return json.dumps(log_record)

# Initialize Logger
logger = logging.getLogger("api_logger")
handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(JsonFormatter())
logger.addHandler(handler)
logger.setLevel(logging.INFO)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace "*" with your specific domain
    allow_methods=["*"],
    allow_headers=["*"],
)

class message(BaseModel):
    content: str
    
class post_message(message):
    id: UUID
    created_at: datetime
    send_response: str


class QuestionRequest(BaseModel):
    question: str

class AnswerResponse(BaseModel):
    answer: str

@app.post("/api/ask_ai", response_model=AnswerResponse)
async def get_ai_response(request: QuestionRequest):
    
    CONFIG = configparser.ConfigParser()
    config_path = os.path.join(os.path.dirname(__file__), 'settings/dev.ini')
    CONFIG.read(config_path)    
    
    context = {
        "endpoint": "/api/ask",
        "question_length": len(request.question),
        "model": "gpt-5-nano"
    }
    
    start_time = time.time()
    logger.info("Received LLM request", extra={"extra_context": context})

    try:
        
        key = CONFIG.get('openai', 'api_key')       
        response_key = cb.Base64Converter.decode_from_base64(key)
        response_key = json.loads(response_key.replace('data:',''))
            

        client = OpenAI(
            api_key=response_key['key']
        )

        response = client.responses.create(
            model="gpt-5-nano",
            input=request.question,
            store=True,
        )
        
        print(response.output_text)
        
        duration = time.time() - start_time
        context.update({"duration_sec": round(duration, 3), "status": "success"})
        
        logger.info("LLM processing complete", extra={"extra_context": context})
        return AnswerResponse(answer=response.output_text)

    except Exception as e:
        context.update({"status": "error", "error_type": type(e).__name__})
        logger.error(f"Request failed: {str(e)}", extra={"extra_context": context})
        raise
    
    

@app.post("/api/ask_llm_ai", response_model=AnswerResponse)
async def get_llm_ai_response(request: QuestionRequest):
    CONFIG = configparser.ConfigParser()
    config_path = os.path.join(os.path.dirname(__file__), 'settings/dev.ini')
    CONFIG.read(config_path)    

    key = CONFIG.get('openai', 'api_key')
    
    response_key = cb.Base64Converter.decode_from_base64(key)
    response_key = json.loads(response_key.replace('data:',''))
    
    context = {
        "endpoint": "/api/ask",
        "question_length": len(request.question),
        "model": "gpt-5-nano"
    }
    
    start_time = time.time()
    logger.info("Received LLM request", extra={"extra_context": context})
            
    try:
        
        llm = ChatOpenAI(model="gpt-5-nano", temperature=0, api_key=response_key['key'])

        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are a helpful assistant."),
            ("human", "{question}")
        ])
        
        chain = prompt | llm
        
        result = await chain.ainvoke({"question": request.question})
        
        duration = time.time() - start_time
        context.update({"duration_sec": round(duration, 3), "status": "success"})
        
        logger.info("LLM processing complete", extra={"extra_context": context})
        return AnswerResponse(answer=result.content)

    except Exception as e:
        context.update({"status": "error", "error_type": type(e).__name__})
        logger.error(f"Request failed: {str(e)}", extra={"extra_context": context})
        raise

@app.post("/encrypt", response_model=post_message)
async def encrypt(data: message):
    CONFIG = configparser.ConfigParser()
    config_path = os.path.join(os.path.dirname(__file__), 'settings/dev.ini')
    CONFIG.read(config_path)    

    response = cb.Base64Converter.encode_to_base64(json.dumps(data.content))
    post = post_message(id=uuid4(), created_at=datetime.now(timezone.utc), send_response=response, content=data.content)
    return post

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
