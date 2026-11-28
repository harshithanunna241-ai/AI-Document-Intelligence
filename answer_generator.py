import os

from dotenv import load_dotenv
from google import genai

from src.rag.retriever import DocumentRetriever


load_dotenv()


class RAGAnswerGenerator:

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY is missing from the .env file."
            )

        self.client = genai.Client(api_key=api_key)
        self.retriever = DocumentRetriever()

    def answer_question(self, question, top_k=3):
        """Answer using documents or general knowledge."""

        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        retrieved_chunks = self.retriever.retrieve(
            query=question,
            top_k=top_k
        )

        context = "\n\n".join(
            chunk["text"] for chunk in retrieved_chunks
        )

        if not context.strip():
            context = "No relevant document context was retrieved."

        prompt = f"""
You are an intelligent AI assistant with document
question-answering and general knowledge capabilities.

Your task is to answer the user's question.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

INSTRUCTIONS:

1. First determine whether the document context contains
   relevant information for answering the question.

2. If the context contains sufficient relevant information,
   answer using the document context.
   Start your response with:
   MODE: DOCUMENT

3. If the context does not contain relevant or sufficient
   information, answer using your general knowledge.
   Start your response with:
   MODE: GENERAL

4. If the context provides only partial information,
   use relevant document information and supplement it
   with general knowledge when necessary.
   Start your response with:
   MODE: DOCUMENT

5. Never pretend general knowledge came from an uploaded
   document.

6. If using general knowledge, clearly indicate that the
   answer is not based on the uploaded documents.

7. Do not invent document sources.

8. Give a helpful, clear and accurate answer.

9. Return your response in this format:

MODE: DOCUMENT or MODE: GENERAL

Your answer here.

"""

        response = self.client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        response_text = (response.text or "").strip()

        if response_text.startswith("MODE: DOCUMENT"):
            answer_mode = "document"
            answer = response_text.replace(
                "MODE: DOCUMENT", "", 1
            ).strip()

        elif response_text.startswith("MODE: GENERAL"):
            answer_mode = "general"
            answer = response_text.replace(
                "MODE: GENERAL", "", 1
            ).strip()

        else:
            answer_mode = "general"
            answer = response_text

        sources = []

        if answer_mode == "document":
            sources = [
                {
                    "file_name": chunk["file_name"],
                    "page": chunk["page"],
                    "chunk": chunk["chunk"]
                }
                for chunk in retrieved_chunks
            ]

        return {
            "question": question,
            "answer": answer,
            "answer_mode": answer_mode,
            "sources": sources
        }


if __name__ == "__main__":
    rag = RAGAnswerGenerator()

    test_questions = [
        "What is artificial intelligence?",
        "Who is the President of India?",
        "Explain Python loops with an example."
    ]

    for question in test_questions:

        result = rag.answer_question(question)

        print("\n" + "=" * 60)
        print("Question:", result["question"])
        print("Mode:", result["answer_mode"])
        print("Answer:", result["answer"])
        print("Sources:", result["sources"])