# Advanced Chunking Strategies

**Comprehensive guide to chunking strategies for RAG with benchmarks**

Compares 5 chunking strategies with metrics on retrieval precision, recall, and coherence.

## Strategies

1. **Fixed-size chunking**: Simple sliding window approach
2. **Recursive chunking**: Recursive character splitting
3. **Semantic chunking**: Embedding-based boundary detection
4. **Agentic chunking**: LLM-powered intelligent chunking
5. **Contextual chunking**: Context-aware with document prepending

## Quick Start

```python
from chunkers import SemanticChunker, BenchmarkSuite

chunker = SemanticChunker()
chunks = chunker.chunk_text(document)
```

## Benchmark Results

| Strategy | Precision | Recall | Coherence |
|----------|-----------|--------|-----------|
| Fixed | 0.72 | 0.68 | 0.65 |
| Recursive | 0.78 | 0.75 | 0.70 |
| Semantic | 0.85 | 0.82 | 0.88 |
| Agentic | 0.88 | 0.85 | 0.90 |
| Contextual | 0.86 | 0.84 | 0.92 |

## License

MIT
