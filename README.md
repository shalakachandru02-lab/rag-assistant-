\# RAG Documentation Assistant



A Retrieval-Augmented Generation (RAG) application that answers questions using FastAPI documentation.



Instead of relying only on an LLM's pre-trained knowledge, this project retrieves relevant passages from a local documentation knowledge base and uses them as context to generate grounded answers with source references.



\## Features



\- \*\*Document ingestion:\*\* Loads Markdown documentation from a local knowledge base.

\- \*\*Text chunking:\*\* Splits documents into manageable chunks with overlapping content.

\- \*\*Semantic search:\*\* Uses SentenceTransformers embeddings to find relevant passages.

\- \*\*Top-k retrieval:\*\* Retrieves the four most relevant chunks for a question.

\- \*\*LLM-powered answers:\*\* Uses an OpenRouter-hosted language model to generate answers from retrieved context.

\- \*\*Source citations:\*\* Includes source references in generated answers.

\- \*\*Out-of-scope handling:\*\* Uses a similarity threshold to avoid answering questions when retrieved context appears insufficient.

\- \*\*Evaluation:\*\* Includes a small evaluation dataset for testing retrieval and answer quality.



\## Architecture



```text

&#x20;      Markdown Documents

&#x20;              |

&#x20;              v

&#x20;       Document Loading

&#x20;              |

&#x20;              v

&#x20;         Text Chunking

&#x20;        (150 words,

&#x20;        30 overlap)

&#x20;              |

&#x20;              v

&#x20;       Embedding Model

&#x20;     all-MiniLM-L6-v2

&#x20;              |

&#x20;              v

&#x20;      Vector Representations

&#x20;              |

&#x20;              v

&#x20;      User Question

&#x20;              |

&#x20;              v

&#x20;       Query Embedding

&#x20;              |

&#x20;              v

&#x20;      Semantic Retrieval

&#x20;          (Top 4)

&#x20;              |

&#x20;              v

&#x20;      Retrieved Context

&#x20;              |

&#x20;              v

&#x20;        OpenRouter LLM

&#x20;              |

&#x20;              v

&#x20;     Answer with Citations

```



\## Tech Stack



\- Python

\- NumPy

\- SentenceTransformers

\- all-MiniLM-L6-v2

\- OpenAI Python SDK

\- OpenRouter API



\## Project Structure



```text

rag-assistant/

│

├── docs/                    # Markdown knowledge base

│

├── rag.py                   # Document loading, chunking,

│                            # embeddings and retrieval

│

├── answer.py                # Context construction and

│                            # LLM-powered answer generation

│

├── eval\_dataset.py          # Evaluation questions

│

├── evaluate.py              # Retrieval evaluation

│

├── evaluate\_answer.py       # Answer evaluation

│

├── .gitignore

└── README.md

```



\## How It Works



\### 1. Document Loading



The application reads Markdown files from the `docs/` directory.



\### 2. Text Chunking



Documents are divided into chunks of 150 words with an overlap of 30 words to preserve context between neighboring chunks.



\### 3. Embedding Generation



The `all-MiniLM-L6-v2` SentenceTransformer model converts document chunks into numerical embeddings.



Embeddings are normalized before similarity comparison.



\### 4. Semantic Retrieval



When a user asks a question, the application generates an embedding for the query and compares it with document embeddings using vector similarity.



The four highest-scoring chunks are retrieved.



\### 5. Answer Generation



The retrieved passages are added to a prompt and sent to an LLM through OpenRouter.



The model is instructed to answer using the retrieved context and include source citations.



\### 6. Out-of-Scope Questions



A similarity threshold of 0.35 is currently used as an initial retrieval filter.



If the highest similarity score is below the threshold, the application returns:



`I couldn't find this in the documents.`



This threshold is a heuristic and requires further evaluation.



\## Setup and Installation



\### 1. Clone the repository



```bash

git clone https://github.com/shalakachandru02-lab/rag-assistant-.git

cd rag-assistant-

```



\### 2. Create a virtual environment



```bash

python -m venv venv

```



Activate it in Git Bash:



```bash

source venv/Scripts/activate

```



\### 3. Install dependencies



```bash

pip install numpy sentence-transformers openai

```



\### 4. Configure the API key



Set your OpenRouter API key as an environment variable.



Git Bash:



```bash

export OPENROUTER\_API\_KEY="your\_api\_key\_here"

```



PowerShell:



```powershell

$env:OPENROUTER\_API\_KEY="your\_api\_key\_here"

```



Never commit API keys or `.env` files to GitHub.



\## Running the Project



\### Run semantic retrieval



```bash

python rag.py

```



\### Generate answers



```bash

python answer.py

```



\### Run retrieval evaluation



```bash

python evaluate.py

```



\### Run answer evaluation



```bash

python evaluate\_answer.py

```



\## Initial Evaluation



The initial evaluation dataset contains:



\- Four answerable FastAPI documentation questions.

\- One out-of-scope question.



Initial observed results:



| Metric | Result |

|---|---:|

| Retrieval Hit@4 | 4/4 (100%) |

| Correct out-of-scope rejection | 1/1 |



\*\*Note:\*\* These results are from a very small initial test dataset. They are preliminary observations, not a claim of production-level accuracy or general reliability.



\## Current Limitations



\- Document embeddings are generated in memory.

\- The current retrieval implementation uses NumPy rather than a dedicated vector database.

\- The evaluation dataset is small.

\- Similarity thresholds require calibration.

\- Generated answers and citations need more comprehensive groundedness evaluation.

\- The application currently uses a command-line interface.



\## Planned Improvements



\- Expand the knowledge base and evaluation dataset.

\- Experiment with chunk sizes and overlap.

\- Implement hybrid search using keyword and semantic retrieval.

\- Explore reranking to improve retrieval relevance.

\- Add conversational memory and contextual follow-up questions.

\- Improve citation validation and answer groundedness.

\- Build an API interface for interacting with the assistant.



\## Learning Objectives



This project explores the fundamental concepts behind Retrieval-Augmented Generation:



\- Document ingestion and preprocessing

\- Text chunking strategies

\- Vector embeddings

\- Semantic similarity search

\- Retrieval-Augmented Generation

\- Prompt engineering and grounding

\- Retrieval and answer evaluation



\## Author



Built as a hands-on project to understand and experiment with Retrieval-Augmented Generation, semantic search and LLM-based question answering.

