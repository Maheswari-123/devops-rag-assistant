from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
# Load environment variables from .env
load_dotenv()
# Initialize Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

print("Gemini LLM initialized successfully!")
# Load the same embedding model used during ingestion
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Connect to the existing ChromaDB
vectorstore = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings
)

print("Connected to ChromaDB successfully!")

# Ask a DevOps troubleshooting question
def ask_question(question):

# Search ChromaDB for the 3 most relevant chunks
    results = vectorstore.similarity_search(question, k=3)

# Display the retrieved results
    for i, document in enumerate(results, start=1):
        print(f"\n--- Result {i} ---")
        print(document.page_content)
        print("Source:", document.metadata["source"])

# Combine retrieved document chunks into one context
    context = "\n\n".join(
        document.page_content for document in results
    )

# Collect unique source filenames
    sources = list(set(
        document.metadata["source"] for document in results
    ))

    print("\nRetrieved context prepared successfully!")

# Create a prompt using the question and retrieved context
    prompt = f"""
    You are a DevOps troubleshooting assistant.

    Answer the user's question using ONLY the information provided in the context.

    If the answer is not available in the context, clearly say:
    "I don't have enough information in the available documentation."

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

# Generate an answer using Gemini
    response = llm.invoke(prompt)

    # Extract the generated answer
    if isinstance(response.content, list):
        answer = "\n".join(
            item["text"]
            for item in response.content
            if item.get("type") == "text"
        )
    else:
        answer = response.content

# Return the answer and source filenames
    return {
        "answer": answer,
        "sources": sources
    }