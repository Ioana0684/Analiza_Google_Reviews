import pandas as pd
import re
#1. citeste fisierul brut
df = pd.read_csv("recenzii.csv", encoding="utf-8")
# 2. Elimină recenziile incomplete
df = df.dropna(subset=["Comentariu", "Rating"])

# 3. Conversie numerică pentru rating
df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")
df = df.dropna(subset=["Rating"])
#4. normalizeaza comentariile la string
df["Comentariu"] = df["Comentariu"].fillna("").astype(str)

# 5. Elimină recenziile prea scurte
df = df[df["Comentariu"].str.split().str.len() > 3]

# 6. Elimină duplicate
df = df.drop_duplicates(subset=["Comentariu"])

# 7. Normalizează textul
def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+", "", text)  # elimină link-uri
    text = re.sub(r"[^a-zăâîșț ]", " ", text)  # păstrăm doar litere și spații
    text = re.sub(r"\s+", " ", text)
    return text.strip()

df["Comentariu"] = df["Comentariu"].apply(clean_text)

#8 elimina recenzii suspecte
df = df[~((df["Rating"] == 5) & (df["Comentariu"].str.split().str.len() < 6))]

# - Rating minim (1) dar comentariu vag (ex: "nasol", "slab", etc.)
cuvinte_vagi = {"nasol", "prost", "slab", "jalnic"}
df = df[~((df["Rating"] == 1) & (df["Comentariu"].isin(cuvinte_vagi)))]

# 9. Elimină recenzii duplicate după utilizator (dacă există coloana User)
if "User" in df.columns:
    df = df.drop_duplicates(subset=["User"], keep="last")

# 10. Salvează datele curățate
df.to_csv("recenzii_curat.csv", index=False, encoding="utf-8")
print("✅ Am salvat fișierul curățat cu", len(df), "recenzii.")
