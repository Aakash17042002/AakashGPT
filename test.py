from agent import get_agent
from database import init_db
from langchain_core.messages import (
    HumanMessage,
    SystemMessage
)
init_db()

agent = get_agent("gemini-3.5-flash-lite")

config={
    "configurable":{
        "thread_id":"test_thread_id",
    }
}

for message_chunk, metadata in agent.stream(
    {'messages': [HumanMessage(content="what is my name?")]},
    config,
    stream_mode='messages'
):
    if message_chunk.content:
        print(message_chunk.content, end="", flush=True)