
import os
import requests

#setare cheie API
SERPAPI_API_KEY = os.getenv("SERPAPI_API_KEY")
SEARCH_QUERY = "Cernica Events"

def get_place_id(query):
    url = "https://serpapi.com/search.json"
    params = {
        "engine": "google_maps",
        "q": query,
        "type": "search",
        "api_key": SERPAPI_API_KEY
    }
    response = requests.get(url, params=params)
    data = response.json()
    results = data.get("local_results", []) or data.get("place_results", [])
    if results:
        return results[0].get("data_id") or results[0].get("place_id")
    return None

place_id = get_place_id(SEARCH_QUERY)
print("Place ID / Data ID:", place_id)

def fetch_reviews(place_id, num_pages=2):
    url = "https://serpapi.com/search.json"
    reviews = []
    next_page_token = None
    for _ in range(num_pages):
        params = {
            "engine": "google_maps_reviews",
            "place_id": place_id,
            "api_key": SERPAPI_API_KEY
        }
        if next_page_token:
            params["next_page_token"] = next_page_token

        response = requests.get(url, params=params)
        data = response.json()
        reviews += data.get("reviews", [])
        next_page_token = data.get("serpapi_pagination", {}).get("next_page_token")
        if not next_page_token:
            break
    return reviews

reviews = fetch_reviews(place_id)
print("Numar recenzii preluate:", len(reviews))
print(reviews[:2])  # primele 2 recenzii





