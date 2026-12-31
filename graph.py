from langgraph.graph import StateGraph,START,END
from typing import TypedDict


class State(TypedDict):
    name:str
    greeting:str

def greeting_node1(state:State):
    name=state["name"]
    greeting=f"Hello {name}, How are you"
    return {"greeting":greeting}

def greeting_node2(state:State):
    name="rahul"
    greeting=f"Hello {name}, How are you"
    return {"greeting":greeting}

builder=StateGraph(State)

builder.add_node("greeting1",greeting_node1)
builder.add_node("greeting2",greeting_node2)


builder.add_edge(START,"greeting1")
builder.add_edge("greeting1","greeting2")
builder.add_edge("greeting2",END)

graph=builder.compile() #execute

result=graph.invoke({"name":"mohan"})

print(result)

print(graph.get_graph().draw_ascii()) 

# print(graph.get_graph().draw_mermaid_png(output_file_path="graph.png"))