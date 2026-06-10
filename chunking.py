import pandas as pd

with open("document.md", "r", encoding="utf-8") as f:
    text = f.read()

sections = text.split("## ")

chunks = []

for section in sections:
    section = section.strip()

    if len(section) > 100:
        chunks.append(section)

df = pd.DataFrame({
    "chunk": chunks
})

df.to_csv(
    "chunks.csv",
    index=False
)

print(f"Saved {len(chunks)} chunks.")