# Main FastAPI server
from fastapi import FastAPI, Request
from fastapi.responses import FileResponse
from app.agent.brain import agent
from app.memory.session import memory
from langchain_core.messages import HumanMessage
import uvicorn

app = FastAPI()

@app.get("/")
def home():
    return FileResponse("public/index.html")

@app.post("/inbound/voice")
async def handle_voice(request: Request):
    """Main voice endpoint"""
    body = await request.json()
    user_text = body.get("transcript", "")
    session_id = body.get("session_id", "default")
    
    # Get language preference
    session_data = memory.get(session_id)
    lang = session_data.get("language", "en")
    
    # Run agent
    result = agent.invoke({
        "messages": [HumanMessage(content=user_text)],
        "session_id": session_id,
        "language": lang
    })
    
    response_text = result["response"]
    
    # Save to memory
    memory.add_message(session_id, "user", user_text)
    memory.add_message(session_id, "assistant", response_text)
    
    return {
        "response": response_text,
        "language": result.get("language", "en")
    }

@app.get("/health")
def health():
    return {"status": "healthy", "latency_ms": 45}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)