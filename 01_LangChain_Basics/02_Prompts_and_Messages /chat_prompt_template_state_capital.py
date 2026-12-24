# from dotenv import load_dotenv
# load_dotenv()

# from langchain_core.messages import init_chat_model
# model = init_chat_model("groq:openai/gpt-oss-20b")
# state = input("Enter the state :")
# # res = model.invoke(f"what the capital of {state}")
# # print(res.content)  

# from langchain_core.prompts import PromptTemplate
# # template = PromptTemplate.from_template("what the capital of {state}")
# # prompt = template.invoke({"state":state})
# # res = model.invoke(prompt)
# # print(res.content)


# from langchain_core.prompts import ChatPromptTemplate
# # template = ChatPromptTemplate.from_template("what the capital of {state}")
# # prompt = template.invoke(prompt)
# # res = model.invoke(prompt)
# # print(res.content)
# # print(template)


# from langchain_core.prompts import ChatPromptTemplate
# template = ChatPromptTemplate.from_messages([
#     ("system", "Answer in one word."),
#     ("human", "What is the capital of {state}?"),
# ])
# prompt = template.invoke({"state": "punjab"})
# res = model.invoke(prompt)
# print(res.content)

from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage
from dotenv import load_dotenv
from rich import print

load_dotenv()


model = init_chat_model("groq:openai/gpt-oss-20b")
# state = input("Enter a input:- ")
# res = model.invoke(f"what is the capital of {state}")
# print(res.content)


from langchain_core.prompts import PromptTemplate

# templet = PromptTemplate.from_template("What is capital od {state}")
# prompt = templet.invoke({"state" : state})
# res = model.invoke(prompt)
# print(res.content)




from langchain_core.prompts import ChatPromptTemplate
template = ChatPromptTemplate.from_messages([
    ("system" , "Answer in one word"),
    ("human" , "What is capital of {state}"),
    ])

prompt = template.invoke({"state" : "punjab"})
res = model.invoke(prompt)
print(res.content)
