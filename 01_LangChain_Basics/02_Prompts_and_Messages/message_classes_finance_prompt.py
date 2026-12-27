from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from rich import print
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

model = init_chat_model("groq:openai/gpt-oss-20b" )
systemprompt = "You are a personal finance chatbot. Be polite and use simple language. Help users make a monthly budget. Give no stock advice. Answer only finance questions. Use a maximum of 3 bullet points."

prompt = input("Enter your question: ")



messages = [
    SystemMessage(content=systemprompt),
    HumanMessage(content=prompt),
]
response = model.invoke(messages)
print(response.content)

