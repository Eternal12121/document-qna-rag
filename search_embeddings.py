import pickle
import numpy as np
import pandas as pd

from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim

# Load model once
model = SentenceTransformer(
    "sentence-transformers/all-mpnet-base-v2"
)

# Load chunks
chunks_df = pd.read_csv("chunks.csv")

# Load embeddings
with open("embeddings.pkl", "rb") as f:
    chunk_embeddings = pickle.load(f)


def get_top_k_chunks(query, k=5):

    query_embedding = model.encode(
        query,
        convert_to_tensor=True
    )

    similarities = cos_sim(
        query_embedding,
        chunk_embeddings
    )[0]

    top_results = similarities.topk(k)

    results = []

    for score, idx in zip(
        top_results.values.tolist(),
        top_results.indices.tolist()
    ):
        results.append({
            "score": score,
            "chunk": chunks_df.iloc[idx]["chunk"]
        })

    return results