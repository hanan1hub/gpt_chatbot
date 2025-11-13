import random
from typing import List

class RuleBasedBot:
    def __init__(self):
        self.responses = {
            "hello": [
                "Hi there! 👋 How can I help you today?",
                "Hello! Great to see you!",
                "Hey! What's on your mind?"
            ],
            "how are you": [
                "I'm doing great! Thanks for asking! 😊",
                "I'm functioning perfectly! How about you?",
                "All systems go! Ready to help you!"
            ],
            "what is your name": [
                "I'm your custom chatbot! You can call me ChatBot!",
                "I'm RuleBot, your rule-based assistant!",
                "I don't have a fancy name yet - just your friendly chatbot!"
            ],
            "help": [
                "I can help you with:\n• Answering questions\n• Having conversations\n• Processing files\n• Telling jokes!\n\nJust ask me anything!",
                "I'm here to chat and help! Try asking me about anything, or upload files for me to process!",
                "I can:\n- Answer your questions\n- Have friendly conversations\n- Help with basic tasks\n- Tell jokes and have fun!"
            ],
            "joke": [
                "Why did the AI cross the road?\nTo get to the other side... of the neural network! 😄",
                "Why do programmers prefer dark mode?\nBecause light attracts bugs! 🐛",
                "What's a computer's favorite beat?\nAn algorithm! 🎵"
            ],
            "thank": [
                "You're welcome! 😊 Happy to help!",
                "Anytime! That's what I'm here for!",
                "No problem! Let me know if you need anything else! 👍"
            ],
            "bye": [
                "Goodbye! Have a wonderful day! 👋",
                "See you later! Come back anytime!",
                "Bye! It was great chatting with you!"
            ],
            "weather": [
                "I wish I had weather data! Maybe check your favorite weather app? 🌤️",
                "I'm not connected to weather services, but I hope it's beautiful where you are!",
                "I can't check the weather, but I'm always here to chat! ☀️"
            ],
            "what can you do": [
                "I can:\n• Chat with you\n• Answer questions\n• Tell jokes\n• Process files you upload\n• Help with basic tasks\n• And much more!",
                "I'm your multi-talented chatbot! I can converse, answer questions, help with files, and keep you company!",
                "I'm here to be your helpful companion! Chat, questions, file processing - you name it!"
            ]
        }
        
        self.default_responses = [
            "That's interesting! Tell me more about that.",
            "I'm not sure I understand completely. Could you rephrase that?",
            "That's a great point! What else would you like to know?",
            "I'm still learning about that topic. Could you ask something else?",
            "That's fascinating! I'd love to hear more of your thoughts on this."
        ]
    
    def get_response(self, message: str) -> str:
        message_lower = message.lower().strip()
        
        # Check for exact matches first
        for pattern, responses in self.responses.items():
            if pattern in message_lower:
                return random.choice(responses)
        
        # Check for keywords with context
        if any(word in message_lower for word in ["python", "programming", "code"]):
            return "I love talking about programming! Python is a great language. What specific coding topic interests you?"
        
        if any(word in message_lower for word in ["ai", "artificial intelligence", "machine learning"]):
            return "AI is fascinating! I'm an example of what AI can do. What would you like to know about artificial intelligence?"
        
        if any(word in message_lower for word in ["file", "upload", "document"]):
            return "I can help process files! Just use the upload button above and I'll analyze them for you."
        
        if any(word in message_lower for word in ["love", "hate", "feel", "emotion"]):
            return "That sounds emotional! I'm here to listen and help however I can."
        
        # Default response for anything else
        return random.choice(self.default_responses)