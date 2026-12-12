import os
from google import genai

knowledge="""
Python is a programming language.
Python supports lists and tuples.
A list stores multiple values.
A tuple cannot be modified.
A dictionary stores key-value pairs.
A function is a reusable block of code.
Machine Learning is a branch of AI.
Deep Learning uses neural networks.
RAG stands for Retrieval-Augmented Generation.
RAG retrieves information before generating answers.
"""

print("Knowledge created successfully ")
print(knowledge)

chunks= knowledge.strip().split("\n")
print("Chunks created successfully!")
print("Number of chunks ", len(chunks))
for i, chunk in enumerate(chunks):
  print("Chunk", i+1, ":", chunk)

from sentence_transformers import SentenceTransformer
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
embeddings = model.encode(chunks)
print("Embeddings created successfully!")
print("Shape:", embeddings.shape)

import numpy as np
import faiss
#convert json embeddings to float
embedding_array= np.array(embeddings).astype('float32')
#create faiss
index= faiss.IndexFlatL2(384)
#store the json embeddings
index.add(embedding_array)
print("Embedding json is successfully stored in faiss ")
print(embedding_array.shape)
print("Total vectors: ", index.ntotal)

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

import gradio as gr
import numpy as np
def chatbot(message, history):
    # Convert the question to an embedding
    question_embedding = model.encode([message])
    # Search FAISS for the 3 closest chunks
    distances, results = index.search(
        np.array(question_embedding).astype("float32"),
        3
    )
    # Build context from the retrieved chunks
    context = ""
    for i in results[0]:
        if i >= 0:  # Skip missing results
            context += chunks[i] + "\n"
    # Create the prompt after collecting all retrieved chunks
    prompt = f"""
Answer the question using only the information in the context.
If the context does not contain the answer, say you don't know.
Context:
{context}
Question: {message}
Give a simple and clear answer.
"""
    # Generate an answer with Gemini
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )
    return response.text
app = gr.ChatInterface(
    fn=chatbot,
    title="My RAG AI Chatbot",
    description="Ask questions about Python and Artificial Intelligence."
)
app.launch(share=False)
