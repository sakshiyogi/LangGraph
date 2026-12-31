from dotenv import load_dotenv
from typing import Annotated, TypedDict
from langchain_core.messages import HumanMessage
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
# from langchain_core

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

def add_numbers(a:int, b:int):
    """add two numbers and return their sum"""
    return a + b

tools = [add_numbers]

llm_with_tools = llm.bind_tools(tools)

class State(TypedDict):
    messages: Annotated[list, add_messages]

def assistant(state: State):
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}

#tools node

tool_node=ToolNode(tools)    

builder=StateGraph(State)

builder.add_node("assistant",assistant)
builder.add_node("tools",tool_node)

builder.add_edge(START,"assistant")

builder.add_conditional_edges(
    "assistant",
    tools_condition,
    {"tools":"tools",
    END:END}
)

builder.add_edge("tools","assistant")

graph = builder.compile()

#print(graph.get_graph().draw_ascii())

#print(graph.get_graph().draw_mermaid_png(output_file_path="graph2.png"))

# response=graph.invoke({
#     "messages":[HumanMessage(content="tell me the exactlly two numbers had been changed before?")]   
# })

# for message in response["messages"]:
#     print(message)


response1=graph.invoke({
    "messages":[HumanMessage(content="What is 2+2?")]   
})

for message in response1["messages"]:
    print(f"{type(message).__name__}\t: {message.text if message.content else message.tool_calls}")