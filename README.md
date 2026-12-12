# Tunisia Travel Guide (RAG)

A small travel guide chatbot that runs locally with Ollama. It searches a text file of notes about Tunisia and gives the closest ones to a language model, which writes the answer.

## How it works

1. `all-minilm` finds the 3 notes closest in meaning to the question.
2. `llama3.2:1b` answers using those notes.

## Setup

Install [Ollama](https://ollama.com/download), then run:

```bash
ollama pull llama3.2:1b
ollama pull all-minilm
python3 -m venv .venv
source .venv/bin/activate
pip install ollama
python travel_guide_rag.py
```

Type `quit` to exit.

## Add information

Add one fact or place per line in `tunisia.txt`, in English, then restart the program.

## Limitations

- The small model can make mistakes, so check important information.
- Each question is answered on its own, with no chat memory.
- No live prices or opening hours.

## Next steps

- Fetch information from the Wikivoyage API
- Save the results with their source and date
