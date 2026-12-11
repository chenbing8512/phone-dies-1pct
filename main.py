import os

LINE = "My phone died at 1% mid-text, so my last words to my family are 'ok see y' — now they think I was kidnapped mid-sentence."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
print(f"Wrote {len(LINE)} characters to /output/entry.txt")
