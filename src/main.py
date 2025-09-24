from anthropic import Anthropic
from config import CLAUDE_API_KEY
import os

print(f"API Key loaded: {'*' * 10}{CLAUDE_API_KEY[-4:] if CLAUDE_API_KEY else 'None'}")
print(f"Environment variable direct check: {'*' * 10}{os.getenv('CLAUDE_API_KEY')[-4:] if os.getenv('CLAUDE_API_KEY') else 'None'}")

class ClaudeAssistant:
    def __init__(self):
        self.client = Anthropic(api_key=CLAUDE_API_KEY)

    def get_response(self, prompt: str) -> str:
        try:
            message = self.client.messages.create(
                model="claude-3-haiku-20240307",
                max_tokens=1000,
                temperature=0.7,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )
            return message.content[0].text
        except Exception as e:
            return f"Error: {str(e)}"

def main():
    assistant = ClaudeAssistant()
    
    print("Claude API Demo (type 'quit' to exit)")
    print("-" * 50)
    
    while True:
        user_input = input("\nYour question: ")
        
        if user_input.lower() == 'quit':
            break
            
        response = assistant.get_response(user_input)
        print("\nClaude's response:")
        print(response)

if __name__ == "__main__":
    main()