from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_classic.agents import create_tool_calling_agent
from langchain_classic.agents import AgentExecutor
from tools import search_tool, wiki_tool,save_tool

load_dotenv()

class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]
# LLM
llm = ChatGroq(model="llama-3.1-8b-instant")
# parser
parser = PydanticOutputParser(pydantic_object=ResearchResponse)

# set up prompt

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a research assistant that will help generate a research paper. Answer the user query and use necessary tools. You may call only these tools names: search, wikipedia, save_text_to_file. Wrap the output in this format and provide no other text \n{format_instructions}"),
        ("placeholder", "{chat_history}"),
        ("human", "{query}"),
        ("placeholder", "{agent_scratchpad}")
    ]
).partial(format_instructions=parser.get_format_instructions())

tools = [search_tool, wiki_tool, save_tool]
# build agent
agent = create_tool_calling_agent(
    # amazonq-ignore-next-line
    # amazonq-ignore-next-line
    llm=llm,
    tools=tools,
    prompt=prompt
)

# test agent
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True
)

query=input("What is in your mind? ")
raw_response = agent_executor.invoke({"query": query})
try:
    structured_response = parser.parse(raw_response.get("output"))
    print(structured_response)
except Exception as e:
    print("Error parsing response:", e, "\nRaw response was:", raw_response)

