

\# University AI Assistant





\### 1. Project Description



This project is a University AI Assistant developed using

Retrieval-Augmented Generation (RAG).



It allows users to upload university PDF documents and ask

questions based on the information in those documents.



The system uses Hybrid Retrieval and Reranking to improve

the accuracy and relevance of retrieved information.



\### 2. Technologies Used



\- Python 3.12

\- LangChain

\- Ollama

\- Llama 3.2 3B

\- Qwen3 Embedding 0.6B

\- ChromaDB

\- BM25

\- CrossEncoder

\- Streamlit



\### 3. Main Features



\- Upload multiple university PDF documents.

\- Extract and process PDF content.

\- Retrieve relevant information using vector search.

\- Retrieve information using BM25 keyword search.

\- Combine results using Reciprocal Rank Fusion (RRF).

\- Rerank documents using CrossEncoder.

\- Generate answers using Llama 3.2.

\- Display document names and page numbers as sources.

\- Compare Basic RAG and Enhanced RAG.



\### 4. Project Structure



```text

University\_RAG\_Assistant/

│

├── data/

├── rag\_env/

│

├── ingest.py

├── rag\_pipeline.py

├── evaluation.py

├── evaluation\_dataset.json

├── app.py

├── requirements.txt

└── README.md

```



\### 5. Installation



First, create a virtual environment:



```bash

py -3.13 -m venv rag\_env

```



Activate the environment:



```powershell

.\\rag\_env\\Scripts\\Activate.ps1

```



Install the required libraries:



```bash

pip install -r requirements.txt

```



Install Ollama from:



https://ollama.com/



Download the required models:



```bash

ollama pull llama3.2:3b

```



```bash

ollama pull qwen3-embedding:0.6b

```



\### 6. How to Run the Project



\*\*Step 1:\*\* Place university PDF documents inside the

`documents` folder.



\*\*Step 2:\*\* Process the documents:



```bash

python ingest.py

```



\*\*Step 3:\*\* Start the Streamlit application:



```bash

streamlit run app.py

```



\*\*Step 4:\*\* Upload PDF documents and ask questions

through the application.



\### 7. Evaluation



The system compares Basic RAG and Enhanced RAG using:



\- Recall@5

\- Mean Reciprocal Rank (MRR)

\- Answer Correctness

\- Average Response Time (Latency)



Run the evaluation:



```bash

python evaluation.py

```



The experimental results are saved in

`evaluation\_results.csv`.



\### 8.Expected Outcome



The expected outcome is an improved University AI

Assistant that retrieves relevant information from

multiple university PDF documents and generates

document-based answers.



