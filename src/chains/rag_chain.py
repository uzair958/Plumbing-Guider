"""
RAG pipeline: combines KB retriever + memory + Groq LLaMA
"""

from langchain.chains import ConversationalRetrievalChain
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from ..llm.groq_llm import get_groq_llm
from ..memory.short_term import get_short_term_memory
# from ..memory.long_term import get_long_term_retriever
from ..config import KB_VECTORSTORE_DIR, EMBEDDING_MODEL


def get_rag_chain():
	llm = get_groq_llm()

	# Load existing Knowledge Base vectorstore
	embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
	kb_vectordb = Chroma(persist_directory=KB_VECTORSTORE_DIR, embedding_function=embeddings)
	kb_retriever = kb_vectordb.as_retriever(search_kwargs={"k": 3})

	# Long-term memory retriever (reserved for future use)
	# long_term_memory = get_long_term_retriever()
	
	# System behavior and response style
	system_text = (
		"You are a helpful, safety-conscious assistant that guides people with their home plumbing needs. "
		"Answer clearly and practically. Prefer step-by-step instructions, basic diagnostics, and preventative tips. "
		"If a task is unsafe, requires licensed work, or risks water damage, advise contacting a professional. "
		"Use only the provided context and common plumbing knowledge; avoid speculation."
	)
	prompt = ChatPromptTemplate.from_messages([
		("system", system_text),
		("system", "Use the following retrieved context to answer. If not relevant, say so and give general safe guidance.\n\n{context}"),
		("human", "Chat History:\n{chat_history}\n\nQuestion: {question}"),
	])

	# Short-term memory
	short_term_memory = get_short_term_memory()

	chain = ConversationalRetrievalChain.from_llm(
		llm=llm,
		retriever=kb_retriever,
		memory=short_term_memory,
		return_source_documents=True,
		verbose=True,
		combine_docs_chain_kwargs={"prompt": prompt},
	)

	return chain


# Compatibility alias for older imports

def build_rag_chain():
	return get_rag_chain()
