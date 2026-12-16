from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

model = ChatGroq(model='openai/gpt-oss-20b')
response = model.invoke('pm of india')
print(response.content)