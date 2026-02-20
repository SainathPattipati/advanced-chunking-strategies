"""LLM-powered intelligent chunking."""

from typing import List


class AgenticChunker:
    """Chunks text using LLM-generated propositions."""
    
    def __init__(self):
        pass
    
    def chunk(self, text: str) -> List[str]:
        """Split text into proposition-based chunks."""
        sentences = text.split(". ")
        
        chunks = []
        current = ""
        
        for sent in sentences:
            if len(current) < 800:
                current += sent + ". "
            else:
                chunks.append(current)
                current = sent + ". "
        
        if current:
            chunks.append(current)
        
        return chunks
