from groq import Groq 
from rich import print
from dotenv import load_dotenv
load_dotenv()
import os 
 
GROQ_API_KEY = os.getenv("GROQ_API_KEY") 

client = Groq(api_key=GROQ_API_KEY)  
res=client.chat.completions.create(
        model = "openai/gpt-oss-20b",
        messages = [
            {"role": "user",
             "content": "You are a personal finance chatbot."},
        #     {"role": "user",
        #     "content": "Be polite and use simple language"},
        #     {"role": "user",
        #      "content": "Help users make a monthly budget."},
        #     {"role": "user",
        #      "content": "Give no stock advice. Answer only finance questions."},
        #     {"role": "user",
        #      "content": "Use a maximum of 3 bullet points."},
        ]
)

print(res.choices[0].message.content)