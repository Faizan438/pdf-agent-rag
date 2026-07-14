import os
import chromadb
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

GEMINI_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_KEY:
    raise ValueError("Error: GEMINI_API_KEY Environment variable not found! Please check your .env file.")

ai_client = genai.Client(api_key=GEMINI_KEY)

# ChromaDB Client
chroma_client = chromadb.PersistentClient(path="./pdf_rag_db")
collection = chroma_client.get_or_create_collection(name="pdf_knowledge")

def search_pdf_database(query: str) -> str:
    """
    When a user asks a question related to a PDF, resume, policy, or book,
      this tool searches the database and returns the top three most relevant paragraphs.
    """
    print(f"\n🔍 [Agent Action] PDF Database search query: '{query}'")
    db_results = collection.query(query_texts=[query], n_results=3)
    
    if db_results['documents'] and db_results['documents'][0]:
        combined_context = "\n---\n".join(db_results['documents'][0])
        return combined_context
    return "Sorry!No relevant information was found in the database."

agent_tools = [search_pdf_database]

print("\n==================================================")
print("AUTONOMOUS PDF CHATBOT AGENT ACTIVE!")
print("Ask a question about the PDF. Type 'bye' to exit.")
print("==================================================")

while True:
    user_query = input("\n User: ").strip()
    
    if user_query.lower() in ['exit', 'quit', 'bye']:
        print("Allah Hafiz!")
        break
        
    if not user_query:
        continue

    system_instruction = """
     You are a highly reliable and trustworthy PDF Document Assistant.
      You have access to the search_pdf_database tool
    
    Rules:
    1. When the user asks a question, search the database for the relevant context.
    2. Respond only and strictly based on that context, in Roman Urdu.
    3. If the answer is not found in the context, clearly say:
    "Sorry! I couldn't find any information related to this in the PDF file."
     Do not fabricate or hallucinate any information.
   """
    try:
        response = ai_client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_query,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                tools=agent_tools,
                temperature=0.0  
            )
        )
        print(f"AI: {response.text.strip()}")
        
    except Exception as e:
        print(f"Error: {e}")