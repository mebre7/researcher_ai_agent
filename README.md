# Researcher AI Agent

This folder contains a small CLI research assistant built with LangChain and Groq.

The agent accepts a user query, uses tools to gather information, and returns a structured response with:

- topic
- summary
- sources
- tools_used

## What This Project Does

- Uses Groq chat model (`llama-3.1-8b-instant`) as the LLM.
- Uses tool calling to collect information from the web and Wikipedia.
- Supports saving generated research text to a local file.
- Parses model output into a strict Pydantic schema.

## Folder Contents

- `main.py`: Entry point. Builds the prompt, creates the tool-calling agent, runs the query, and prints structured output.
- `tools.py`: Defines available tools:
	- `search` (DuckDuckGo search)
	- `wikipedia` (Wikipedia query)
	- `save_text_to_file` (append text into `research_output.txt`)
- `requirements.txt`: Python dependencies.
- `test.py`: Small sample/test file.

## Requirements

- Python (recommend 3.10+)
- A Groq API key

## Installation

I have added my local virtual environment to `.gitignore`.

Create your own virtual environment and install dependencies from `requirements.txt`.

### Linux / macOS

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Windows (Command Prompt)

```bat
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in this folder and set:

```env
GROQ_API_KEY=your_groq_api_key_here
```

`main.py` loads this using `python-dotenv`.

## Run

### Linux / macOS

```bash
python main.py
```

### Windows (PowerShell or Command Prompt)

```bat
python main.py
```

Then enter your research query when prompted:

```text
What is in your mind?
```

## Output Format

The agent output is parsed into this schema:

```text
topic: str
summary: str
sources: list[str]
tools_used: list[str]
```

If the model output does not match the schema, the raw response is printed for debugging.

## Notes

- The search tool requires `ddgs` (already included in `requirements.txt`).
- Tool names expected by the agent are: `search`, `wikipedia`, and `save_text_to_file`.
