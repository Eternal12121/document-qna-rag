import pandas as pd
import pickle

from sentence_transformers import SentenceTransformer

print("Loading chunks...")

df = pd.read_csv("chunks.csv")

chunks = df["chunk"].tolist()

print("Loading model...")

model = SentenceTransformer(
    "sentence-transformers/all-mpnet-base-v2"
)

print("Generating embeddings...")

embeddings = model.encode(
    chunks,
    show_progress_bar=True
)

with open(
    "embeddings.pkl",
    "wb"
) as f:
    pickle.dump(
        embeddings,
        f
    )

print("Embeddings saved.")