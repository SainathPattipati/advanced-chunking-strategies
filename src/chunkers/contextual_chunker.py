"""Context-aware chunking with document context."""

from typing import List


class ContextualChunker:
    """Chunks text with document context prepended."""
    
    def __init__(self, context_size: int = 100):
        self.context_size = context_size
    
    def chunk(self, text: str, context: str = "") -> List[str]:
        """Split text with context preservation."""
        chunks = text.split("\n\n")
        return [context + "\n\n" + chunk for chunk in chunks]
