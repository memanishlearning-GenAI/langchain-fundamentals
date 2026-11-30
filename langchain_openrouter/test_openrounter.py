from langchain_openrouter import ChatOpenRouter

from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenRouter(
    model="nvidia/nemotron-3-ultra-550b-a55b:free",
    temperature=0.7,
    max_tokens=1024,
    
)

messages = [
    (
        "system",
        "You are a helpful assistant"
    ),
    ("human",
    "What is the capital of India")
]
ai_msg = llm.invoke(messages)
print(ai_msg.text)