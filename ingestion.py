
from pathlib import Path

from src.utils.pdf_processor import process_pdf
from src.rag.vector_store import VectorStore


class DocumentIngestion:
    def __init__(self):
        self.vector_store = VectorStore()

    def ingest_pdf(self, pdf_path):
        """Process a PDF and store its chunks in the vector database."""

        pdf_path = Path(pdf_path)

        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF not found: {pdf_path}")

        processed_data = process_pdf(pdf_path)

        chunks = processed_data["chunks"]

        stored_count = self.vector_store.add_chunks(
            chunks=chunks,
            file_name=processed_data["file_name"]
        )

        return {
            "file_name": processed_data["file_name"],
            "total_pages": processed_data["total_pages"],
            "total_chunks": processed_data["total_chunks"],
            "stored_chunks": stored_count
        }


if __name__ == "__main__":
    ingestion = DocumentIngestion()
    print("Document ingestion module ready.")
