
from pathlib import Path
import chromadb
from sentence_transformers import SentenceTransformer


# Persistent storage location
VECTOR_DB_PATH = "vectorstore/chroma_db"

# Embedding model
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"


class VectorStore:
    def __init__(self):
        Path(VECTOR_DB_PATH).mkdir(parents=True, exist_ok=True)

        self.client = chromadb.PersistentClient(
            path=VECTOR_DB_PATH
        )

        self.collection = self.client.get_or_create_collection(
            name="document_chunks"
        )

        self.embedding_model = SentenceTransformer(
            EMBEDDING_MODEL_NAME
        )

    def add_chunks(self, chunks, file_name):
        """Store PDF chunks and their embeddings."""

        if not chunks:
            return 0

        texts = [chunk["text"] for chunk in chunks]

        embeddings = self.embedding_model.encode(
            texts,
            convert_to_numpy=True
        ).tolist()

        ids = [
            f"{file_name}_{chunk['page']}_{chunk['chunk']}"
            for chunk in chunks
        ]

        metadatas = [
            {
                "file_name": file_name,
                "page": chunk["page"],
                "chunk": chunk["chunk"]
            }
            for chunk in chunks
        ]

        self.collection.upsert(
            ids=ids,
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas
        )

        return len(chunks)

    def search(self, query, top_k=5):
        """Search the vector database for relevant chunks."""

        query_embedding = self.embedding_model.encode(
            [query],
            convert_to_numpy=True
        ).tolist()

        results = self.collection.query(
            query_embeddings=query_embedding,
            n_results=top_k
        )

        return results

    def get_collection_count(self):
        """Return the total stored chunk count."""

        return self.collection.count()


if __name__ == "__main__":
    store = VectorStore()
    print("Vector store initialized successfully.")
    print("Stored chunks:", store.get_collection_count())
