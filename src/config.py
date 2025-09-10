import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Embedding model (HuggingFace sentence transformers)
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Paths
CHROMA_DIR = "vectorstore"
KB_VECTORSTORE_DIR = os.path.join(CHROMA_DIR, "kb")
MEMORY_VECTORSTORE_DIR = os.path.join(CHROMA_DIR, "memory")
DATA_DIR = "data"
