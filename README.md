# Gen_AI

## RAG Workshop

A two-day workshop on retrieval-augmented generation. The chatbot searches ten short Python and AI facts with MiniLM and FAISS, then asks Gemini to answer using the closest matches.

### Google Colab

Open [RAG_Workshop.ipynb](RAG_Workshop/RAG_Workshop.ipynb) in Colab. Add `GEMINI_API_KEY` in Secrets and grant the notebook access. Run the cells in order. The final cell creates a public Gradio link. Stop the runtime when finished to prevent further API usage.

### Run locally

From the repository root, use a Python environment with `GEMINI_API_KEY` set and run

```sh
cd RAG_Workshop
python -m pip install -r requirements.txt
python chatbot.py
```

Open the local Gradio URL and try “What is a tuple?” The first run downloads the embedding model. Gemini receives the question and retrieved text. API usage may incur charges.
