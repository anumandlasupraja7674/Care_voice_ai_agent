# Session memory using Redis
import redis
import json
import os
from dotenv import load_dotenv

load_dotenv()

class Memory:
    def __init__(self):
        try:
            self.redis_client = redis.from_url(os.getenv("REDIS_URL"))
            self.redis_client.ping()
        except:
            print("⚠️ Redis not connected - using in-memory fallback")
            self.redis_client = None
            self._memory = {}
    
    def save(self, session_id: str, key: str, value):
        data = self.get(session_id)
        data[key] = value
        json_data = json.dumps(data)
        
        if self.redis_client:
            self.redis_client.set(f"session:{session_id}", json_data, ex=3600)
        else:
            self._memory[session_id] = data
    
    def get(self, session_id: str):
        if self.redis_client:
            data = self.redis_client.get(f"session:{session_id}")
            return json.loads(data) if data else {"history": [], "language": "en"}
        return self._memory.get(session_id, {"history": [], "language": "en"})
    
    def add_message(self, session_id: str, role: str, content: str):
        data = self.get(session_id)
        history = data.get("history", [])
        history.append({"role": role, "content": content})
        data["history"] = history
        self.save(session_id, "history", history)
        
        # Track language preference
        if content in ["hi", "ta", "en"]:
            self.save(session_id, "language", content)

memory = Memory()