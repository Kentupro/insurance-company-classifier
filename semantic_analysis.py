import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

COMPANIES_FILE = "company_list.csv"
TAXONOMY_FILE = "insurance_taxonomy.xlsx"
OUTPUT_FILE = "semantic_consistency_analysis.csv"

MODEL_NAME = "all-MiniLM-L6-v2"

companies = pd.read_csv(COMPANIES_FILE)
taxonomy = pd.read_excel(TAXONOMY_FILE)
taxonomy.columns = ["label"]

print(f"Companies loaded: {len(companies)}")
print(f"Taxonomy labels loaded: {len(taxonomy)}")


def safe_text(x):
    if pd.isna(x):
        return ""
    return str(x)

model = SentenceTransformer(MODEL_NAME)


desc_texts = companies["description"].apply(safe_text).tolist()
tag_texts = companies["business_tags"].apply(safe_text).tolist()
cat_texts = companies["category"].apply(safe_text).tolist()
niche_texts = companies["niche"].apply(safe_text).tolist()


desc_emb = model.encode(desc_texts, show_progress_bar=True)
tag_emb = model.encode(tag_texts, show_progress_bar=True)
cat_emb = model.encode(cat_texts, show_progress_bar=True)
niche_emb = model.encode(niche_texts, show_progress_bar=True)


print("Computing semantic similarities")

companies["sim_desc_niche"] = [
    cosine_similarity([desc_emb[i]], [niche_emb[i]])[0][0]
    for i in range(len(companies))
]

companies["sim_desc_category"] = [
    cosine_similarity([desc_emb[i]], [cat_emb[i]])[0][0]
    for i in range(len(companies))
]

companies["sim_tags_niche"] = [
    cosine_similarity([tag_emb[i]], [niche_emb[i]])[0][0]
    for i in range(len(companies))
]

print("\nSemantic similarity statistics:")
print(companies[
    ["sim_desc_niche", "sim_desc_category", "sim_tags_niche"]
].describe())


print("\nHigh semantic similarity (desc ↔ niche) but niche is generic:")
high_sim = companies[
    (companies["sim_desc_niche"] > 0.6) &
    (companies["niche"].str.contains("Other|Miscellaneous", na=False))
]

print(high_sim[["description", "niche", "sim_desc_niche"]].head(5))

print("\nLow semantic similarity (desc ↔ niche) but category is specific:")
low_sim = companies[
    (companies["sim_desc_niche"] < 0.2) &
    (companies["category"].notna())
]

print(low_sim[["description", "category", "sim_desc_niche"]].head(5))

companies.to_csv(OUTPUT_FILE, index=False)

print(f"\nSemantic analysis exported to: {OUTPUT_FILE}")

