import os
from sentence_transformers import SentenceTransformer
from rank_bm25 import BM25Okapi
import chromadb
from chromadb.utils import embedding_functions

# 1. Force CPU usage (Since you have the Intel UHD 620)
import torch
device = "cpu"

# 2. Load the Local "Brain" (The 1GB model)
print("Loading local embedding model...")
model = SentenceTransformer('all-MiniLM-L6-v2', device=device)

# 3. Load your Smart Chunks
with open("smart_chunks.txt", "r") as f:
    # Split by the separator we used in the build script
    data = f.read().split("\n---\n")
    # Clean up empty strings
    smart_chunks = [c.strip() for c in data if c.strip()]

# 4. Setup BM25 (Keyword Search)
tokenized_corpus = [doc.lower().split() for doc in smart_chunks]
bm25 = BM25Okapi(tokenized_corpus)

# 5. The Search Function (Hybrid: Semantic + Keywords)
def hybrid_search(query, top_n=3):
    # A. Semantic Search (The "Vibe")
    query_embedding = model.encode(query)
    # (Simplified for this project, we'll just use BM25 for now to test)
    
    # B. Keyword Search (BM25)
    tokenized_query = query.lower().split()
    results = bm25.get_top_n(tokenized_query, smart_chunks, n=top_n)
    return results

# 6. Test it!
print("\n--- Plasma Research Assistant Ready ---")
user_query = "What are the three criteria that define an 'ideal' plasma?"
print(f"Query: {user_query}")
answers = hybrid_search(user_query)

for i, ans in enumerate(answers):
    print(f"\nResult {i+1}:")
    print(ans)