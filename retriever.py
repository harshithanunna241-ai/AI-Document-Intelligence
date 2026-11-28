
from src.rag.vector_store import VectorStore


class DocumentRetriever:
    def __init__(self):
        self.vector_store = VectorStore()

    def retrieve(self, query, top_k=3):
        """Retrieve relevant document chunks for a query."""

        if not query or not query.strip():
            raise ValueError("Query cannot be empty.")

        results = self.vector_store.search(
            query=query,
            top_k=top_k
        )

        documents = results.get("documents", [[]])
        metadatas = results.get("metadatas", [[]])
        distances = results.get("distances", [[]])

        retrieved_chunks = []

        if documents and documents[0]:
            for i, text in enumerate(documents[0]):
                metadata = metadatas[0][i] if metadatas and metadatas[0] else {}
                distance = distances[0][i] if distances and distances[0] else None

                retrieved_chunks.append({
                    "text": text,
                    "file_name": metadata.get("file_name", "unknown"),
                    "page": metadata.get("page"),
                    "chunk": metadata.get("chunk"),
                    "distance": distance
                })

        return retrieved_chunks


if __name__ == "__main__":
    retriever = DocumentRetriever()
    results = retriever.retrieve("What is artificial intelligence?")

    for result in results:
        print(result)
