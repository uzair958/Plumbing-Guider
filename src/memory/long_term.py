from typing import Optional

from ..ingestion.embed_store import load_vector_store


def get_long_term_retriever(top_k: int = 4):
    vector_store = load_vector_store()
    return vector_store.as_retriever(search_kwargs={"k": top_k}) 