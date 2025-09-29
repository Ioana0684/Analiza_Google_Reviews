from serpapi import GoogleSearch
import json
import os

SERPAPI_API_KEY = os.getenv("SERPAPI_API_KEY")

params = {
    "engine": "google_maps",
    "q": "Lara Sweets",
    "hl": "ro",
    "api_key": SERPAPI_API_KEY
}

search = GoogleSearch(params)
results = search.get_dict()   # aici se definește results

# toată secțiunea place_results
print(json.dumps(results.get("place_results", {}), indent=2, ensure_ascii=False))

#  extragere rating
google_rating = results.get("place_results", {}).get("rating")

print("⭐ Rating mediu Google:", google_rating)