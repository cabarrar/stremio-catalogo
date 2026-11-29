import json
import os
import urllib.request

MDBLIST_JSON_URL = "https://mdblist.com/lists/garycrawfordgc/sci-fi-shows/json/"
OUTPUT_PATH = "catalog/series/sci_fi_shows.json"

req = urllib.request.Request(
    MDBLIST_JSON_URL,
    headers={"User-Agent": "Mozilla/5.0"}
)

with urllib.request.urlopen(req) as response:
    items = json.loads(response.read().decode("utf-8"))

metas = []
for item in items:
    imdb_id = item.get("imdb_id")
    if not imdb_id:
        continue

    media_type = "series" if item.get("mediatype") == "show" else "movie"

    metas.append({
        "id": imdb_id,
        "type": media_type,
        "name": item.get("title", ""),
        "releaseInfo": str(item.get("release_year", "")),
        "poster": f"https://images.metahub.space/poster/small/{imdb_id}/img"
    })

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump({"metas": metas}, f, ensure_ascii=False, indent=2)

print(f"Catálogo actualizado con {len(metas)} elementos.")
