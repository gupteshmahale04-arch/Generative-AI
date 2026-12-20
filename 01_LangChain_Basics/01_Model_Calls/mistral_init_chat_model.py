from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model = init_chat_model("mistralai:open-mistral-nemo")
response = model.invoke("What is the capital of India?")
print(response.content)