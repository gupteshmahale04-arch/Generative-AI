from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from rich import print

load_dotenv()

model = init_chat_model("groq:openai/gpt-oss-20b" ,temperature=0.9, max_tokens=150)
response = model.invoke("What is the finance ?")
print(response.content)