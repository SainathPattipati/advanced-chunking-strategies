"""Recursive character text splitting."""

from typing import List


class RecursiveChunker:
    """Recursively chunks text by various delimiters."""
    
    def __init__(self, max_size: int = 1024):
        self.max_size = max_size
    
    def chunk(self, text: str) -> List[str]:
        """Recursively split text."""
        if len(text) <= self.max_size:
            return [text]
        
        chunks = []
        for delimiter in ["\n\n", "\n", ". ", " "]:
            if delimiter in text:
                parts = text.split(delimiter)
                current = ""
                for part in parts:
                    if len(current) + len(part) < self.max_size:
                        current += part + delimiter
                    else:
                        if current:
                            chunks.append(current)
                        current = part + delimiter
                if current:
                    chunks.append(current)
                return chunks
        
        return [text[:self.max_size]]
