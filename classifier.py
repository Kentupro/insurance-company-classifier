import pandas as pd
import re
companies = pd.read_csv("company_list.csv")
taxonomy = pd.read_excel("insurance_taxonomy.xlsx")
taxonomy.columns = ["label"]


def normalize(text):
    if pd.isna(text):
        return ""
    text = str(text).lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


NICHE_RULES = {
    # Veterinary & animal health
    "veterinary": ["Veterinary Clinics"],

    # Pet-related services
    "pet grooming": ["Pet Grooming Services"],
    "dog grooming": ["Pet Grooming Services"],
    "animal grooming": ["Pet Grooming Services"],

    "pet boarding": ["Pet Boarding Services"],
    "dog boarding": ["Pet Boarding Services"],
    "kennel": ["Pet Boarding Services"],

    "animal training": ["Animal Training Services", "Animal Trainers"],
    "dog training": ["Animal Training Services", "Animal Trainers"],
    "pet training": ["Animal Training Services", "Animal Trainers"],

    # Landscaping & gardening
    "landscaping": ["Landscaping Services"],
    "lawn care": ["Landscaping Services"],
    "grounds maintenance": ["Landscaping Services"],
    "garden maintenance": ["Gardening Services"],
    "gardening": ["Gardening Services"],
    "horticulture": ["Gardening Services"],

    # Tree services
    "tree service": ["Tree Services - Pruning / Removal"],
    "tree removal": ["Tree Services - Pruning / Removal"],
    "tree trimming": ["Tree Services - Pruning / Removal"],
    "arborist": ["Tree Services - Pruning / Removal"],
    "pruning": ["Tree Services - Pruning / Removal"],

    # Forestry / timber
    "timber": ["Timber Harvesting Operations"],
    "logging": ["Timber Harvesting Operations"],
    "forestry": ["Timber Harvesting Operations"],
    "lumber": ["Timber Harvesting Operations"],

    # Agriculture services
    "agricultural equipment": ["Agricultural Equipment Services"],
    "farm equipment": ["Agricultural Equipment Services"],
    "tractor": ["Agricultural Equipment Services"],

    "pesticide": ["Pesticide Application Services"],
    "herbicide": ["Pesticide Application Services"],
    "pest control": ["Pesticide Application Services"],

    "soil nutrient": ["Soil Nutrient Application Services"],
    "fertilizer": ["Soil Nutrient Application Services"],
    "soil treatment": ["Soil Nutrient Application Services"],

    # Plant & nursery
    "plant nursery": ["Ornamental Plant Nurseries"],
    "ornamental plant": ["Ornamental Plant Nurseries"],
    "nursery": ["Ornamental Plant Nurseries"],

    # Livestock
    "livestock": ["Livestock Dealer Services"],
    "cattle": ["Livestock Dealer Services"],
    "animal dealer": ["Livestock Dealer Services"],
    "farm animals": ["Livestock Dealer Services"],

    # Fishing & hunting
    "fishing": ["Fishing and Hunting Services"],
    "commercial fishing": ["Fishing and Hunting Services"],
    "hunting": ["Fishing and Hunting Services"],
    "game hunting": ["Fishing and Hunting Services"],
}

def classify_by_niche(niche):
    niche = normalize(niche)
    labels = []

    for keyword, mapped_labels in NICHE_RULES.items():
        if keyword in niche:
            labels.extend(mapped_labels)

    return list(set(labels))


def classify_company(row):
    #niche
    labels = classify_by_niche(row["niche"])
    if labels:
        return labels

    #category
    labels = classify_by_niche(row["category"])
    if labels:
        return labels

    return ["Out of scope"]



companies["insurance_label"] = companies.apply(classify_company, axis=1)
print(companies["insurance_label"].value_counts())
companies.to_csv(
    "companies_with_insurance_labels.csv",
    index=False
)

