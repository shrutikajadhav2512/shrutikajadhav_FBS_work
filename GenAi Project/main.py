
import os
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI


# Load environment variables
load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found in .env file")


# STEP 1: Load PDF
pdf_path = "data/sample.pdf"

loader = PyPDFLoader(pdf_path)

documents = loader.load()

print("PDF loaded successfully!")
print("Total pages:", len(documents))


# STEP 2: Text Chunking
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = text_splitter.split_documents(documents)

print("Total chunks:", len(chunks))


# STEP 3: Create Embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Embeddings created successfully!")


# STEP 4: Store vectors in FAISS
vector_db = FAISS.from_documents(
    chunks,
    embeddings
)

print("FAISS vector database created!")


# STEP 5: Create Retriever
retriever = vector_db.as_retriever(
    search_kwargs={"k": 3}
)


# STEP 6: Initialize Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=API_KEY

)


# STEP 7: Ask questions
while True:

    question = input("\nAsk a question about your PDF (or type exit): ")

    if question.lower() == "exit":
        print("Chatbot closed!")
        break

    if not question.strip():
        print("Please enter a question.")
        continue

    # STEP 8: Retrieve relevant documents
    relevant_docs = retriever.invoke(question)

    context = "\n\n".join(
        doc.page_content for doc in relevant_docs
    )

    # STEP 9: Create prompt
    prompt = f"""
    You are a helpful PDF question answering assistant.

    Answer only using the given context.

    If the answer is not available in the context,
    say that the answer is not available in the PDF.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    # STEP 10: Generate answer
    response = llm.invoke(prompt)

    if isinstance(response.content, list):
        answer_text = response.content[0]['text']
    else:
        answer_text = response.content

    print("\nAnswer:")
    print(answer_text)

    # STEP 11: Display source pages
    print("\nSource pages:")

    for doc in relevant_docs:
        print(doc.metadata.get("page", 0) + 1)
