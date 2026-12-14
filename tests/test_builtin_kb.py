from pathlib import Path

import numpy as np

from rag import KnowledgeBase, RAGConfig


class KeywordEmbedder:
    """Deterministic embedder for smoke tests; no model download or API calls."""
    vocabulary = [
        "docker", "container", "restart", "logs", "git", "commit",
        "linux", "disk", "sql", "query", "vpn", "network",
    ]

    def encode(self, texts, **kwargs):
        rows = []
        for text in texts:
            tokens = set(text.lower().replace("-", " ").split())
            rows.append(np.array([float(term in tokens) for term in self.vocabulary], dtype=np.float32))
        return np.vstack(rows)


def test_built_in_runbooks_are_present_and_retrievable():
    kb_dir = Path(__file__).parents[1] / "data" / "kb"
    docs = [(path.name, path.read_text(encoding="utf-8")) for path in sorted(kb_dir.glob("*.md"))]
    assert len(docs) >= 5

    kb = KnowledgeBase(
        embedder=KeywordEmbedder(),
        config=RAGConfig(use_faiss=False, chunk_size=900, chunk_overlap=100),
    )
    assert kb.add_documents(docs) > 0

    cases = [
        ("Docker container keeps restarting what should I check", "docker.md"),
        ("How do I undo the last git commit", "git.md"),
        ("Linux server disk is full", "linux.md"),
        ("Why is my SQL query slow", "sql.md"),
        ("VPN will not connect", "vpn.md"),
    ]
    for question, expected_source in cases:
        hits = kb.search(question, k=3)
        assert hits, f"No retrieval results for: {question}"
        assert hits[0]["source"] == expected_source
