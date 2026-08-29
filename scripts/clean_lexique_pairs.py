from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
INPUT_CSV = BASE_DIR / "data" / "processed" / "bambara_clean.csv"
OUTPUT_FULL = BASE_DIR / "data" / "processed" / "lexique_complet_nettoye.csv"
OUTPUT_PAIRS = BASE_DIR / "data" / "processed" / "paires_traduction.csv"

# Load cleaned source.
df = pd.read_csv(INPUT_CSV, encoding="utf-8")

# Remove duplicates and normalize string columns.
df = df.drop_duplicates(subset=["bambara_1"])
df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)

df["transcription_1"] = df["transcription_1"].str.replace("ɛ", "è")
df["transcription_2"] = df["transcription_2"].str.replace("ɛ", "è")

df_trad = df[["bambara_1", "francais"]].copy()
df_trad.columns = ["bambara", "francais"]

df.to_csv(OUTPUT_FULL, index=False, encoding="utf-8")
df_trad.to_csv(OUTPUT_PAIRS, index=False, encoding="utf-8")

print(f"- Fichier complet sauvegarde: {OUTPUT_FULL} ({len(df)} entrees)")
print(f"- Paires de traduction sauvegardees: {OUTPUT_PAIRS}")
