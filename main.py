#AI TRANSLATER APP

from agent import build_agent
from speech import speech_to_text



print("Welcome to the AI Voice Translator Agent")

agent = build_agent()

mode = input("Choose input type (text/voice): ")

if mode == "voice":
    user_input = speech_to_text()
else:
    user_input = input("Enter your text: ")

target_lang= input("Enter target language: ")

user_prompt = f"""
Detect the language of this text and translate it to {target_lang}:
{user_input}
"""

# calling the agent
response = agent.invoke({
    "messages": [
        {"role": "user", "content": user_prompt}
    ]
})

print("\nFinal Output:")
print(response["messages"][-1].content)



 
