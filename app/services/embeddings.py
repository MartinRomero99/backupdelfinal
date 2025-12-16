from typing import List
from fastapi import HTTPException
from ..core.config import co
from ..core.logger import log


def embed_text(texts: List[str]):
    """Genera embeddings desde Cohere."""
    try:     
        response = co.embed(
            texts=texts,
            model="embed-multilingual-v3.0",
            input_type="search_document",
            embedding_types=["float"]
        )
        return response.embeddings.float_
    except Exception as e:
        log(f"ERROR generando embeddings: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="El servicio externo no pudo procesar la solicitud en este momento."
        )

def embed_query(query: str):
    """Embedding optimizado para consultas."""
    try:       
        response = co.embed(
            texts=[query],
            model="embed-multilingual-v3.0",
            input_type="search_query",
            embedding_types=["float"]
        )
        return response.embeddings.float_[0]   
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail="El servicio externo no pudo procesar la solicitud en este momento."
        )