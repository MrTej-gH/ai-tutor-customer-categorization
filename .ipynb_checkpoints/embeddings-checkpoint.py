# embeddings.py
import faiss, numpy as np
from sentence_transformers import SentenceTransformer

class EmbeddingSearch:
    def __init__(self, data_df):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.data = data_df
        self.embeddings = self.model.encode(data_df['desc_clean'], convert_to_numpy=True)
        self.index = faiss.IndexFlatIP(self.embeddings.shape[1])
        faiss.normalize_L2(self.embeddings)
        self.index.add(self.embeddings)

    def search(self, query, k=5):
        q_emb = self.model.encode([query], convert_to_numpy=True)
        faiss.normalize_L2(q_emb)
        D, I = self.index.search(q_emb, k)
        results = self.data.iloc[I[0]][['description', 'category']]
        results['similarity'] = D[0]
        return results
