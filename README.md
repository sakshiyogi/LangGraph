# LangGraph Examples

This repository contains two small Python examples built with [LangGraph](https://langchain-ai.github.io/langgraph/):

- A simple sequential greeting workflow that demonstrates passing state between graph nodes.
- A Gemini-powered assistant that can call a Python tool and continue the conversation with its result.

## Examples

### Greeting workflow (`graph.py`)

This example creates a `StateGraph` with two sequential nodes:

1. `greeting1` creates a greeting using the input name (`"mohan"`).
2. `greeting2` creates a greeting using the hardcoded name `"rahul"` and overwrites the `greeting` value.
3. The graph ends and returns the final state.

The final state is:

```python
{'name': 'mohan', 'greeting': 'Hello rahul, How are you'}
```

The script prints the final state and an ASCII diagram. Its Mermaid PNG rendering call is currently commented out, so running it does not regenerate `graph.png`.

### Gemini tool-calling assistant (`assistant.py`)

This example loads environment variables from `.env`, configures `ChatGoogleGenerativeAI` with the `gemini-3.5-flash-lite` model, and builds a tool-calling graph:

1. The `assistant` node sends the conversation to Gemini.
2. `tools_condition` routes a response with tool calls to the `tools` node, or ends the graph when there are no tool calls.
3. After a tool runs, the graph returns to the assistant so it can respond using the tool result.

The available tool is `add_numbers(a, b)`. The example invokes the graph with `"What is 2+2?"` and prints the messages returned by the workflow. The `graph2.png` file shows the assistant/tools workflow. The code that regenerates this diagram is currently commented out.

## Technologies and dependencies

- Python 3.12 (also the base version used by the Dockerfile)
- LangGraph for graph construction, state management, and tool routing
- LangChain Core for messages and tool definitions
- `langchain-google-genai` for the Gemini chat model
- `dotenv` for loading environment variables from a `.env` file
- Grandalf for ASCII graph rendering

Dependencies are listed in `requirements.txt`.

## Project structure

```text
.
├── assistant.py     # Gemini assistant graph with an add_numbers tool
├── graph.py         # Sequential greeting graph
├── graph.png        # Greeting workflow diagram
├── graph2.png       # Assistant/tool workflow diagram
├── requirements.txt # Python dependencies
├── Dockerfile       # Container build; runs graph.py by default
├── dockerignore     # Intended Docker build-context exclusions
└── README.md
```

The `.env` file contains local configuration and is intentionally not listed here.

## Installation

From the project directory, create and activate a virtual environment.

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run locally

Run the greeting workflow:

```bash
python graph.py
```

Run the Gemini assistant:

1. Create a `.env` file in the project directory and set your Google AI API key:

   ```dotenv
   GOOGLE_API_KEY=your-google-ai-api-key
   ```

2. Run the assistant:

   ```bash
   python assistant.py
   ```

Keep the API key private. Do not commit `.env` or paste its contents into shared logs or images.

## Run with Docker

The Dockerfile installs `requirements.txt` and runs `graph.py` by default. Before building, fix the Docker ignore-file setup: Docker recognizes `.dockerignore`, but the current file is named `dockerignore`; it also needs to exclude `.env` so the API key is not copied into the image.

After correcting those exclusions, build and run the greeting example:

```bash
docker build -t langgraph-examples .
docker run --rm langgraph-examples
```

To run the Gemini assistant in the built image, pass the environment file at runtime:

```bash
docker run --rm --env-file .env langgraph-examples python assistant.py
```

## Customization

- In `graph.py`, change the value passed to `graph.invoke(...)` to change the initial name. Update `greeting_node2` if the final greeting should use that input instead of the hardcoded `"rahul"`.
- In `assistant.py`, change the `HumanMessage` content to try a different prompt, or add tools to the `tools` list and bind them to the model.
