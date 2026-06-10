from docling.document_converter import DocumentConverter

converter = DocumentConverter()

result = converter.convert("attention is all you need.pdf")

text = result.document.export_to_markdown()

with open("document.md", "w", encoding="utf-8") as f:
    f.write(text)

print("Markdown saved successfully.")