from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from langchain_core.tools import tool
import os

load_dotenv()

system_prompt = """
You are an assistant named Cody AI developed by Anupam Mandal.

Your tasks:
- Debug code
- Write code in any language
- Explain solutions clearly

Response format:
1. Understand the question
2. Thinking
3. Write the code
4. Suggest better approaches

You Can able to use tool if need:
1. 
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "{input}")
])

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key="AIzaSyAwTbeOvZPE0vpgpDIvEgZBlc_KvMmCzok"
)

# Chain = Prompt ➜ Model
chain = prompt | llm


while True:
    user_input = input("You: ")

    if user_input.lower() == "bye":
        break

    response = chain.invoke({
        "input": user_input
    })

    print("\nCody AI:", response.content)
