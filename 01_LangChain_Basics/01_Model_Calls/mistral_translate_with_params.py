from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import SystemMessage, HumanMessage

load_dotenv()
systemprompt = "You are a helpful assistant that translates English to French."

prompt = "Translate the following English text to French: 'Hello, how are you?'"
message =[
    HumanMessage(content=prompt),
    SystemMessage(content=systemprompt)
]

model = init_chat_model("mistralai:open-mistral-nemo",temperature=0.2,max_tokens=100000000000)
response = model.invoke(message)
print(response.content)