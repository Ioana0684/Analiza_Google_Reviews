import os
import csv
from serpapi import GoogleSearch
import json
import time

# 1. Setează cheia API
SERPAPI_API_KEY = os.getenv("SERPAPI_API_KEY")

# 2. data_id pentru Cernica Events (din căutarea anterioară)
DATA_ID = "0x40b1fb4961572e6f:0xfb1e85f3d8703fd9"

# 3. Funcție care ia recenzii cu paginare
def fetch_reviews(data_id, max_pages=25):
    all_reviews = []
    next_page_token = None

    for page in range(max_pages):
        params = {
            "engine": "google_maps_reviews",
            "data_id": data_id,
            "hl": "ro",
            "api_key": SERPAPI_API_KEY
        }

        # Dacă avem token pentru următoarea pagină, îl adăugăm
        if next_page_token:
            params["next_page_token"] = next_page_token

        search = GoogleSearch(params)
        results = search.get_dict()

        # Dacă nu există reviews, oprim scriptul
        if "reviews" not in results:
            print("⚠️ Nu am găsit recenzii pe pagina", page+1)
            print(json.dumps(results, indent=2, ensure_ascii=False))
            break

        # Adăugăm recenziile găsite
        reviews = results["reviews"]
        all_reviews.extend(reviews)

        print(f"✅ Pagina {page+1}: am găsit {len(reviews)} recenzii")

        # Verificăm dacă există pagină următoare
        next_page_token = results.get("serpapi_pagination", {}).get("next_page_token")
        if not next_page_token:
            break  # nu mai sunt pagini

        # Mică pauză (ca să nu blocăm API-ul)
        time.sleep(2)

    return all_reviews


# 4. Luăm recenziile
reviews = fetch_reviews(DATA_ID, max_pages=40)

# 5. Salvăm recenziile într-un CSV
if reviews:
    with open("recenzii.csv", mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["User", "Rating", "Data", "Comentariu"])  # antet

        for r in reviews:
            user = r.get("user", {}).get("name", "Anonim")
            rating = r.get("rating", "")
            date = r.get("date", "")
            comentariu = r.get("snippet", "")
            writer.writerow([user, rating, date, comentariu])

    print(f"🎉 Am salvat {len(reviews)} recenzii în recenzii.csv")
else:
    print("⚠️ Nu am găsit recenzii deloc.")
