import fitz

doc = fitz.open("data/raw/judgments/Centre_For_Public_Interest_Litigation_vs_Union_Of_India_on_13_January_2026.PDF")

for page in doc:
    text = page.get_text()
    print(len(text))
    print(text[:200])
    break