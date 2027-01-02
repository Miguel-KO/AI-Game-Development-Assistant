from document_loader import load_documents


CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150


def create_chunks(documents):

    all_chunks = []

    for document in documents:

        text = document["text"]

        start = 0

        while start < len(text):

            end = start + CHUNK_SIZE

            chunk_text = text[start:end]

            all_chunks.append({
                "text": chunk_text,
                "source": document["source"],
                "page": document["page"]
            })

            start += CHUNK_SIZE - CHUNK_OVERLAP

    return all_chunks


if __name__ == "__main__":

    documents = load_documents()

    chunks = create_chunks(documents)

    for i in range(len(chunks) - 1):

        current = chunks[i]
        next_chunk = chunks[i + 1]

        if (current["source"] == next_chunk["source"]
                and current["page"] == next_chunk["page"]
                and len(current["text"]) == CHUNK_SIZE):

            overlap = current["text"][-CHUNK_OVERLAP:]
            next_start = next_chunk["text"][:CHUNK_OVERLAP]

            print("Overlap works:", overlap == next_start)
            break

        
    print("Total documents/pages:", len(documents))
    print("Total chunks created:", len(chunks))

    for chunk in chunks[:3]:

        print("\nSource:", chunk["source"])
        print("Page:", chunk["page"])
        print("Chunk:", chunk["text"][:200])