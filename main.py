import os
from langchain.agents import create_agent 
from langchain.chat_models import init_chat_model 
from langgraph.checkpoint.memory import InMemorySaver
from prompts import system_prompt 
from tools import search_tool, file_management_tools, execute_command
from models import Response 
from dotenv import load_dotenv 

#loading the environment variables 
load_dotenv()
model_name = os.getenv('model_name')
model_provider = os.getenv('model_provider')

tools = [search_tool, execute_command] + file_management_tools

model = init_chat_model(
    model_name,
    model_provider=model_provider,
    temperature=0.7,
)



#llm_structured = llm.with_structured_output(Response)
agent = create_agent(
    model=model,
    tools=tools,
    system_prompt=system_prompt,
    checkpointer=InMemorySaver(),
    response_format=Response,
)


