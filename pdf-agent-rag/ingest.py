import os
import chromadb
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv

load_dotenv()

def load_and_chunk_pdf(pdf_path: str):
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"Error: '{pdf_path}' File not found in the folder!")
        
    print(f"Reading the PDF: {pdf_path}...")
    reader = PdfReader(pdf_path)
    full_text = ""
    
    for index, page in enumerate(reader.pages):
        text = page.extract_text()
        if text:
            full_text += f"\n--- Page {index+1} ---\n" + text
            
    print(f"PDF has been read! Total characters: {len(full_text)}")
    
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=150,
        length_function=len
    )
    
    chunks = splitter.split_text(full_text)
    print(f"Text has been {len(chunks)} split into chunks.")
    return chunks

def save_to_vector_db(chunks):
    print("Connecting to the ChromaDB database...")
    chroma_client = chromadb.PersistentClient(path="./pdf_rag_db")
    collection = chroma_client.get_or_create_collection(name="pdf_knowledge")
    
    existing_count = collection.count()
    if existing_count > 0:
        print(f"The database already contains {existing_count} chunks. Resetting them...")
        chroma_client.delete_collection("pdf_knowledge")
        collection = chroma_client.get_or_create_collection(name="pdf_knowledge")

    print("Uploading chunks to the Vector Database...")
    documents_list = [chunk for chunk in chunks]
    ids_list = [f"id_{i}" for i in range(len(chunks))]
        
    collection.add(
        documents=documents_list,
        ids=ids_list
    )
    print(f"Congrats! {len(documents_list)} The Chunks have been uploaded to Database!")

if __name__ == "__main__":
    pdf_filename = "sample.pdf"  
    try:
        pdf_chunks = load_and_chunk_pdf(pdf_filename)
        save_to_vector_db(pdf_chunks)
    except Exception as e:
        print(e)