\# AI-Powered Document Intelligence \& Q\&A System



An AI-powered document assistant that combines Retrieval-Augmented Generation (RAG) with general AI question answering. Upload PDF documents, retrieve relevant information using semantic search, and ask questions through an interactive chat interface.



\## Features



\- \*\*PDF Upload:\*\* Upload PDF documents through the web interface or API.

\- \*\*PDF Text Extraction:\*\* Extract text from uploaded PDF documents using PyPDF.

\- \*\*Text Chunking:\*\* Split documents into manageable text chunks.

\- \*\*Embeddings:\*\* Generate semantic embeddings using Sentence Transformers.

\- \*\*Vector Database:\*\* Store and retrieve document embeddings using ChromaDB.

\- \*\*Semantic Search:\*\* Retrieve relevant document chunks based on user queries.

\- \*\*AI Question Answering:\*\* Generate answers using Google's Gemini API.

\- \*\*Hybrid Q\&A:\*\* Answer document-related questions using document context and general questions using general AI knowledge.

\- \*\*Source References:\*\* Return document, page and chunk information for document-based answers.

\- \*\*FastAPI Backend:\*\* REST API for document uploads and question answering.

\- \*\*Streamlit Frontend:\*\* Interactive chat-based application.

\- \*\*Upload Validation:\*\* File type, PDF signature, empty file, file size and PDF parsing checks.

\- \*\*Automated Tests:\*\* API validation and edge-case testing using pytest.



\## Architecture



```text

User

&#x20;|

&#x20;v

Streamlit Frontend

&#x20;|

&#x20;v

FastAPI Backend

&#x20;|

&#x20;+---- PDF Upload

&#x20;|       |

&#x20;|       v

&#x20;|   PDF Extraction

&#x20;|       |

&#x20;|       v

&#x20;|   Text Chunking

&#x20;|       |

&#x20;|       v

&#x20;|   Sentence Transformers

&#x20;|       |

&#x20;|       v

&#x20;|   ChromaDB Vector Store

&#x20;|

&#x20;+---- Question

&#x20;        |

&#x20;        v

&#x20;    Semantic Retrieval

&#x20;        |

&#x20;        v

&#x20;    Gemini AI

&#x20;        |

&#x20;        v

&#x20;    Document or General Answer

&#x20;        |

&#x20;        v

&#x20;    Sources + Answer

```



\## Technology Stack



| Component | Technology |

|---|---|

| Programming Language | Python |

| Frontend | Streamlit |

| Backend | FastAPI |

| AI Model API | Google Gemini |

| Embedding Model | all-MiniLM-L6-v2 |

| Vector Database | ChromaDB |

| PDF Processing | PyPDF |

| Text Chunking | LangChain Text Splitters |

| Testing | Pytest |

| Environment Management | Python Virtual Environment |



\## Project Structure



```text

AIDocumentIntelligence/

|

├── src/

│   ├── api/

│   │   └── server.py

│   ├── rag/

│   │   ├── answer\_generator.py

│   │   ├── ingestion.py

│   │   ├── retriever.py

│   │   └── vector\_store.py

│   ├── utils/

│   │   └── pdf\_processor.py

│   └── core/

|

├── frontend/

├── documents/

├── vectorstore/

├── tests/

│   └── test\_api.py

├── logs/

├── app.py

├── main.py

├── create\_test\_pdf.py

├── requirements.txt

├── .env

├── .gitignore

└── README.md

```



\## Installation and Setup



\### 1. Clone the repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd AIDocumentIntelligence

```



\### 2. Create a virtual environment



```bash

python -m venv venv

```



\### 3. Activate the virtual environment



\*\*Windows:\*\*



```cmd

venv\\Scripts\\activate

```



\### 4. Install dependencies



```bash

pip install -r requirements.txt

```



\### 5. Configure environment variables



Create a `.env` file in the project root directory.



```env

GEMINI\_API\_KEY=your\_gemini\_api\_key

```



Never commit API keys or secrets to GitHub.



\### 6. Start the FastAPI backend



```bash

python -m uvicorn src.api.server:app --reload --host 127.0.0.1 --port 8000

```



Backend URL:



http://127.0.0.1:8000



Swagger documentation:



http://127.0.0.1:8000/docs



\### 7. Start the Streamlit frontend



Open a separate terminal, activate the virtual environment, and run:



```bash

streamlit run app.py

```



Frontend URL:



http://localhost:8501



\## API Endpoints



| Method | Endpoint | Description |

|---|---|---|

| GET | `/` | API welcome message |

| GET | `/health` | Health check |

| POST | `/upload` | Upload and index PDF |

| POST | `/ask` | Ask a question |



\### Upload a PDF



Endpoint:



```text

POST /upload

```



Accepts PDF documents for processing and indexing.



\### Ask a Question



Endpoint:



```text

POST /ask

```



Example request:



```json

{

&#x20; "question": "What is artificial intelligence?",

&#x20; "top\_k": 3

}

```



\## How It Works



1\. The user uploads a PDF document.

2\. The system extracts text from the PDF.

3\. Extracted text is split into chunks.

4\. Sentence Transformers generates embeddings.

5\. Embeddings and document metadata are stored in ChromaDB.

6\. The user submits a question.

7\. The system retrieves relevant document chunks.

8\. Gemini generates a response using relevant context or general knowledge.

9\. The application displays the answer and source information when applicable.



\## Testing



Automated testing was performed using Pytest.



Test coverage includes:



\- Root endpoint.

\- Health endpoint.

\- Non-PDF upload rejection.

\- Invalid PDF signature rejection.

\- Empty upload rejection.

\- Oversized file rejection.

\- Empty question validation.

\- Invalid `top\_k` validation.

\- Missing upload file validation.

\- Question length validation.

\- Invalid `top\_k` data type.



\### Run tests



```bash

python -m pytest tests/test\_api.py -v

```



\*\*Verified test result:\*\* 12 tests passed.



Additional manual validation was performed for upload security and multi-document retrieval.



\## Security and Validation



\- PDF extension validation.

\- PDF signature verification.

\- Maximum upload size of 10 MB.

\- Empty file rejection.

\- PDF parsing validation.

\- Safe filename handling.

\- Unique filenames to prevent overwriting.

\- Question length validation.

\- `top\_k` range validation.

\- Error handling and logging.



\## Limitations



\- AI-generated answers may contain inaccuracies.

\- Retrieval quality depends on document content and embedding quality.

\- Scanned PDFs may require OCR, which is not currently implemented.

\- Gemini API availability and usage limits may affect responses.

\- The application is intended for educational and research purposes.



\## Future Improvements



\- OCR for scanned PDFs.

\- Document deletion and management.

\- Authentication and authorization.

\- Advanced retrieval techniques.

\- Re-ranking retrieved chunks.

\- Deployment to cloud infrastructure.

\- Performance monitoring.

\- Expanded automated integration testing.



\## Project Status



\*\*Core application:\*\* Functionally verified.



\*\*Automated API validation:\*\* 12 tests passed.



\*\*Multi-document functionality:\*\* Manually verified.



\*\*Security checks:\*\* Manually verified for tested upload cases.



\*\*Documentation:\*\* Project documentation prepared.



This project demonstrates an end-to-end AI document intelligence application using RAG, semantic search, vector storage, API development and AI-powered question answering.



\---



Developed as an AI/ML portfolio project.



