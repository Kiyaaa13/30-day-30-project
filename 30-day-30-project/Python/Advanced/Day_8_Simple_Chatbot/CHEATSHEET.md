# Day 8: Simple Chatbot - Code + Cheatsheet

## 📝 Code (main.py)

```python
import re
from datetime import datetime

class SimpleBot:
    def __init__(self, name="PyBot"):
        self.name = name
        self.patterns = {
            r'hello|hi|hey': 'Hello! How can I help you?',
            r'what\'?s your name': f'I am {self.name}, nice to meet you!',
            r'how are you': 'I\'m doing great! How about you?',
            r'what time is it': lambda: f'Current time: {datetime.now().strftime("%H:%M:%S")}',
            r'help|command': self.show_commands(),
            r'bye|goodbye|exit': 'Goodbye! See you later!',
        }
    
    def show_commands(self):
        return """
Available commands:
- Say hello
- Ask my name
- Ask how I'm doing
- Ask for time
- Say goodbye
"""
    
    def get_response(self, user_input):
        """Get bot response using regex pattern matching"""
        user_input = user_input.lower().strip()
        
        for pattern, response in self.patterns.items():
            if re.search(pattern, user_input):
                # If response is callable (lambda), call it
                if callable(response):
                    return response()
                return response
        
        return "I don't understand. Try 'help' for commands."
    
    def chat(self):
        """Main chatbot loop"""
        print(f"🤖 {self.name} is online! (Type 'bye' to exit)")
        print("-" * 40)
        
        while True:
            user_input = input("\nYou: ").strip()
            if not user_input:
                continue
            
            response = self.get_response(user_input)
            print(f"{self.name}: {response}")
            
            if 'bye' in user_input.lower() or 'exit' in user_input.lower():
                break


if __name__ == "__main__":
    bot = SimpleBot("PyBot")
    bot.chat()
```

---

## 🎯 Key Concepts

| Concept | Purpose | Example |
|---------|---------|---------|
| `re` module | Regex pattern matching | `re.search(r'hello\|hi', text)` |
| `callable()` | Check if object is function | `callable(lambda_func)` |
| Class attributes | Data stored in class | `self.patterns` |
| Lambda functions | Anonymous functions | `lambda: f"Time: {time.now()}"` |
| Regex patterns | Match text patterns | `r'hello\|hi\|hey'` = hello OR hi OR hey |

---

## 📚 Regex Basics

```python
import re

pattern = r'hello|hi'  # hello OR hi
text = "hello there"

re.search(pattern, text)      # Find match
re.findall(pattern, text)     # Find all matches
re.sub(r'old', 'new', text)  # Replace

# Common patterns:
r'\d'         # Any digit
r'\w'         # Word character
r'\s'         # Whitespace
r'.'          # Any character
r'*'          # 0 or more
r'+'          # 1 or more
r'?'          # 0 or 1
```

---

## 💡 Video Script (30 sec)

1. "Hari 8: Simple Chatbot dengan Regex! 🤖" (2s)
2. [Demo conversation] (8s)
3. "Regex patterns untuk match berbagai input" (15s)
4. [Show more examples] (5s)

---

## 🎯 NLP Progression

- Day 8: Regex-based (simple patterns)
- Day 9-10: More complex logic
- Future: Use NLP libraries (nltk, spacy)
