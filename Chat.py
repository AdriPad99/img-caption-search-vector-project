from pydantic import BaseModel, Field

class Chat(BaseModel):
    
    turn_count: int = 10
    chat_history: list = Field(default_factory=list)
    
    
    def get_turn_count(self):
        
        return self.turn_count
    
    def increment_turn_count(self):
        
        self.turn_count += 1
        
    def decrement_turn_count(self):
        
        self.turn_count -= 1
        
    def get_chat_history(self):
        
        return self.chat_history
    
    def add_to_chat_history(self, chat: dict):
        
        print("added result to chat history...")
        
        self.chat_history.append(chat)
        
    def reset_chat_history(self):
        
        self.chat_history = Field(default_factory=list)