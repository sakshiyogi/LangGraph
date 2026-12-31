# LangGraph Greeting Flow

A minimal Python project demonstrating how to build and run a sequential workflow with [LangGraph](https://langchain-ai.github.io/langgraph/). The graph passes shared state through two nodes, prints the final result and a text representation of the graph, and saves a Mermaid-rendered diagram as `graph.png`.

## What it does

The workflow accepts a `name` in its initial state and runs these steps:

1. `greeting1` creates a greeting using the supplied name.
2. `greeting2` creates another greeting, this time using the hardcoded name `"rahul"`, and replaces the previous `greeting`.
3. The graph ends and returns the updated state.

Because the second node overwrites `greeting`, the final result for the current input is:

```python
{'name': 'mohan', 'greeting': 'Hello rahul, How are you'}
```

The included graph visualization is:

![Greeting workflow graph](graph.png)

## Technologies

- Python
- [LangGraph](https://langchain-ai.github.io/langgraph/) for graph construction, state management, and execution
- [Grandalf](https://github.com/bdcht/grandalf) for ASCII graph rendering

## Project structure

```text
.
├── graph.py          # Defines, compiles, and runs the greeting graph
├── graph.png         # Rendered visualization of the workflow
├── requirements.txt  # Python dependencies
└── README.md
```

## Installation

Use Python 3.10 or later. From the project directory, create and activate a virtual environment, then install the dependencies:

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

Install the requirements:

```bash
python -m pip install -r requirements.txt
```

## Run

Run the graph script from the project directory:

```bash
python graph.py
```

The script prints the final state and an ASCII graph to the terminal. It also writes a Mermaid-rendered graph image to `graph.png`, replacing the existing image. Rendering the PNG may require access to the Mermaid rendering service used by LangGraph.

## Customization

Change the initial input passed to `graph.invoke(...)` in `graph.py` to use a different starting name. To make the final greeting use that input rather than `"rahul"`, update `greeting_node2` to read `state["name"]` instead of assigning a fixed name.