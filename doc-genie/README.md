# Syntax Surgeon

Syntax Surgeon is an AI-powered conversational code assistant that helps developers and students debug, format, and understand Python code efficiently. It runs locally using IBM Granite 3.3 2B Instruct to keep sensitive code private.

Features:

- Natural language interaction with a local LLM
- Python syntax validation using AST
- Automatic formatting with Black and autopep8
- Contextual explanations and error descriptions
- Secure, offline operation with no external APIs

## Project Structure

```
syntax-surgeon/
├── pyproject.toml
├── README.md
├── src/
│   └── syntax_surgeon/
│       ├── __init__.py
│       └── main.py
├── tests/
└── requirements.txt
```

## Getting Started

1. Create a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the CLI:
   ```bash
   python -m syntax_surgeon
   ```

## Development

- Code formatting is enforced with Black and autopep8.
- Tests live in `tests/` and can be run with `pytest`.

## CLI Options

- `--out FILE`      Write preview HTML to FILE (or '-' for stdout)
