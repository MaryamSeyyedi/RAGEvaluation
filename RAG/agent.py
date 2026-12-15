from dotenv import load_dotenv

import tools 
from tools import collecting_info
from objects import Answer
from prompts import AGENT_SYSTEM_PROMPT

from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain.messages import HumanMessage

load_dotenv()

llm = ChatOpenAI(model="gpt-4o", temperature=0.2)
agent = create_agent(
    model=llm,
    tools=[collecting_info],
    system_prompt=AGENT_SYSTEM_PROMPT,
    response_format=Answer
)


def ask(question) -> dict:
    """answer the user's question based on a pdf"""
    
    tools.last_retrieved_context = []
    
    response = agent.invoke(
        {
            "messages":[
                HumanMessage(content=question)
            ]
        }
    )
    
    structured_response = response["structured_response"]
    
    return {
        "answer": structured_response.answer,
        "context": structured_response.context
    }
    