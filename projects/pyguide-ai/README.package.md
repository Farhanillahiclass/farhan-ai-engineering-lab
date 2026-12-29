# PyGuide AI — Smart Python Learning Assistant

PyGuide AI is a beginner-friendly Python learning assistant. It helps learners explore Python concepts through simple explanations, examples, and code snippets.

## Features

- Explains common Python programming concepts.
- Provides examples and code snippets.
- Offers a Streamlit-based interface.
- Includes a command-line interface.
- Uses keyword and intent matching to identify learning topics.
- Keeps CLI topic content in `intents.json`.

## Requirements

- Python installed on your computer.
- pip for installing Python dependencies.

## Installation

1. Extract this ZIP archive.
2. Open a terminal in the extracted `simple_ai_chatbot` folder.
3. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

4. Activate the environment.

   **Windows — Git Bash**
   ```bash
   source .venv/Scripts/activate
   ```

   **Windows — PowerShell**
   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   **Linux/macOS**
   ```bash
   source .venv/bin/activate
   ```

5. Install the dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

## Run the Streamlit interface

```bash
streamlit run app.py
```

The Streamlit app contains its own Python knowledge content and topic browsing/search interface.

## Run the command-line interface

```bash
python main.py
```

The CLI loads topic and response content from `intents.json` and supports direct, substring, and partial-word matching.

## Project files

| File | Purpose |
|---|---|
| `app.py` | Streamlit learning interface |
| `main.py` | Command-line learning assistant |
| `intents.json` | CLI learning topics and responses |
| `requirements.txt` | Python dependencies |
| `project_runner.py` | Project runner support |
| `run.bat` | Windows run helper |
| `setup.bat` | Windows setup helper |
| `test.bat` | Windows test helper |
| `LICENSE` | Project license |

## Notes

- Run commands from the extracted `simple_ai_chatbot` directory.
- Install dependencies before starting the Streamlit interface.
- The Streamlit app and CLI use separate content structures; they are two interfaces in the same project.
- No automated test suite is configured in the project runner metadata.
- This is an educational learning assistant; practising Python remains important.

## License

See the included `LICENSE` file.
