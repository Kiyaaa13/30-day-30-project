# Day 8: Simple Chatbot - main.py

import re
from datetime import datetime

class SimpleBot:
    def __init__(self, name="PyBot"):
        self.name = name
        self.conversation_count = 0
        self.patterns = {
            r'hello|hi|hey': 'Hello! How can I help you?',
            r'what\'?s your name': f'I am {self.name}, nice to meet you!',
            r'how are you': 'I\'m doing great! How about you?',
            r'what time is it|current time': lambda: f'Current time: {datetime.now().strftime("%H:%M:%S")}',
            r'help|commands': 'Commands: hello, name, how are you, time, bye',
            r'thanks|thank you': 'You\'re welcome!',
            r'bye|goodbye|exit|quit': 'Goodbye! See you later!',
        }
    
    def get_response(self, user_input):
        """Get bot response using regex pattern matching"""
        user_input = user_input.lower().strip()
        self.conversation_count += 1
        
        for pattern, response in self.patterns.items():
            if re.search(pattern, user_input):
                if callable(response):
                    return response()
                return response
        
        # Default responses
        if '?' in user_input:
            return "That's an interesting question! I'm still learning though."
        
        return "I don't understand that. Try 'help' for commands."
    
    def chat(self):
        """Main chatbot loop"""
        print("=" * 50)
        print(f"🤖 {self.name} is online!")
        print("Type 'help' for commands or 'bye' to exit")
        print("=" * 50)
        
        while True:
            user_input = input("\nYou: ").strip()
            if not user_input:
                continue
            
            response = self.get_response(user_input)
            print(f"{self.name}: {response}")
            
            if any(word in user_input.lower() for word in ['bye', 'exit', 'quit']):
                print(f"\n📊 Conversation ended. Messages: {self.conversation_count}")
                break


if __name__ == "__main__":
    bot = SimpleBot("PyBot")
    bot.chat()
