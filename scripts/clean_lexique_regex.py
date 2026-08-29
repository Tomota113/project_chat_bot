import re
from pathlib import Path

from pandas import DataFrame

BASE_DIR = Path(__file__).resolve().parents[1]
INPUT_CSV = BASE_DIR / "data" / "raw" / "bambara_francais.csv"
OUTPUT_CSV = BASE_DIR / "data" / "processed" / "lexique_bambara_nettoye.csv"
OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)

pattern = re.compile(
    r"(?P<bambara1>[^,]+),(?P<bambara2>[^\(]+)\( (?P<francais>[^\)]+) \)(?P<transcription1>[^\.]+)\.(?P<transcription2>[^\.]+)\."
)

entries = []
with open(INPUT_CSV, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        match = pattern.match(line)
        if match:
            entries.append(
                {
                    "bambara": match.group("bambara1").strip(),
                    "bambara_variante": match.group("bambara2").strip(),
                    "francais": match.group("francais").strip(),
                    "transcription": match.group("transcription1").strip(),
                    "transcription_variante": match.group("transcription2").strip(),
                }
            )

# Remove duplicates by canonical bambara key.
df = DataFrame(entries).drop_duplicates(subset=["bambara"])
df.to_csv(OUTPUT_CSV, index=False, encoding="utf-8")

print(f"Nettoyage termine. {len(df)} entrees sauvegardees dans {OUTPUT_CSV}")
