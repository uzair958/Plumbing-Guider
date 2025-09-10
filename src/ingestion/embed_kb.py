"""
Ingest knowledge base (txt, pdf) → embeddings → stored in vectorstore/kb/
"""

from langchain_community.document_loaders import DirectoryLoader, TextLoader, PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from src.config import DATA_DIR, KB_VECTORSTORE_DIR, EMBEDDING_MODEL


def create_kb_vectorstore():
	# Load documents (txt + pdf)
	loaders = [
		DirectoryLoader(
			DATA_DIR,
			glob="**/*.txt",
			loader_cls=TextLoader,
			loader_kwargs={"autodetect_encoding": True},
		),
		DirectoryLoader(DATA_DIR, glob="**/*.pdf", loader_cls=PyPDFLoader),
	]
	docs = []
	for loader in loaders:
		docs.extend(loader.load())

	print(f"[KB] Loaded {len(docs)} documents")

	# Split into chunks
	splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
	split_docs = splitter.split_documents(docs)
	print(f"[KB] Split into {len(split_docs)} chunks")

	# Embeddings
	embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

	# Store in Chroma
	vectordb = Chroma.from_documents(split_docs, embeddings, persist_directory=KB_VECTORSTORE_DIR)
	vectordb.persist()
	print(f"[KB] Vectorstore created at {KB_VECTORSTORE_DIR} with {len(split_docs)} chunks")

	return vectordb


if __name__ == "__main__":
	create_kb_vectorstore()
