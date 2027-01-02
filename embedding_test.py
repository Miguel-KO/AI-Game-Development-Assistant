from dotenv import load_dotenv
from google import genai
from google.genai import types

from chunking import create_chunks
from document_loader import load_documents


# Load environment variables
load_dotenv()

# Initialize Gemini
client = genai.Client()

# Load and chunk documentation
documents = load_documents()
chunks = create_chunks(documents)

# Generate an embedding for the first chunk
response = client.models.embed_content(
    model="gemini-embedding-001",
    contents=chunks[0]["text"],
    config=types.EmbedContentConfig(
        task_type="RETRIEVAL_DOCUMENT"
    )
)

# Extract the numerical vector
embedding = response.embeddings[0].values

print("Embedding generated successfully!")
print("Vector dimensions:", len(embedding))
print("First 5 numbers:", embedding[:5])

# Create a sample user question
question = "How do I make a character jump in Unity?"

# Generate an embedding for the question
query_response = client.models.embed_content(
    model="gemini-embedding-001",
    contents=question,
    config=types.EmbedContentConfig(
        task_type="RETRIEVAL_QUERY"
    )
)

query_embedding = query_response.embeddings[0].values

print("\nQuery embedding generated!")
print("Query vector dimensions:", len(query_embedding))
print("First 5 numbers:", query_embedding[:5])
