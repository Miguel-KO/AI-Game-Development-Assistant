import json
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types

from chunking import create_chunks
from document_loader import load_documents


load_dotenv()

client = genai.Client()

documents = load_documents()
chunks = create_chunks(documents)

print("Total chunks:", len(chunks))

BATCH_SIZE = 25

for start in range(0, len(chunks), BATCH_SIZE):

    batch = chunks[start:start + BATCH_SIZE]

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=[chunk["text"] for chunk in batch],
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_DOCUMENT"
        )
    )

    if len(response.embeddings) != len(batch):
        raise ValueError("Embedding count does not match chunk count!")

    for chunk, embedding in zip(batch, response.embeddings):
        chunk["embedding"] = embedding.values

    # Save progress after every batch
    with open("embeddings.json", "w", encoding="utf-8") as file:
        json.dump(chunks[:start + len(batch)], file)

    print(f"Processed {min(start + BATCH_SIZE, len(chunks))}/{len(chunks)} chunks")

    # Wait before sending the next batch
    if start + BATCH_SIZE < len(chunks):
        print("Waiting 20 seconds...")
        time.sleep(20)


print("\nAll embeddings generated and saved!")