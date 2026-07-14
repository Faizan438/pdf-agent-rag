# Autonomous PDF Agentic RAG Chatbot

An advanced, production-ready Document Assistant built with Python, **Google Gemini 2.5 Flash**, and **ChromaDB**. This agent doesn't just match keywords; it dynamically decides when to query the database using **Tool Calling (Function Calling)** to answer user queries with 100% factual accuracy in Roman Urdu/English.

---

- **Agentic Decision Making:** The LLM autonomously decides whether it needs to search the PDF database or handle conversational greetings.
- **Smart Chunking:** Utilizes `RecursiveCharacterTextSplitter` from LangChain with overlapping to ensure zero context loss.
- **Persistent Vector Store:** Powered by ChromaDB for fast, local semantic search.
- **Zero Hallucination Guardrails:** Strict system instructions keep the model's responses strictly bounded by the retrieved context.
- **Environment Isolation:** Uses `.env` for secure API Key management.

---


- **LLM:** Google Gemini 2.5 Flash (`google-genai`)
- **Vector Database:** ChromaDB
- **PDF Parser:** PyPDF
- **Chunking Engine:** LangChain Text Splitters
- **Environment Management:** Python-Dotenv

---

```bash
git clone [https://github.com/Faizan438/pdf-agent-rag.git](https://github.com/Faizan438/pdf-agent-rag.git)
cd pdf-agent-rag