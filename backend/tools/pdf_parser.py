import os
import requests

# Get SerpAPI key from environment
SERPAPI_KEY = os.environ.get("SERPAPI_KEY")


def search_serpapi(query, num=5):
    """Search Google using SerpAPI"""
    if not SERPAPI_KEY:
        raise RuntimeError("SERPAPI_KEY not found in env")

    params = {
        "engine": "google",
        "q": query,
        "api_key": SERPAPI_KEY,
        "num": num,
    }

    r = requests.get("https://serpapi.com/search", params=params, timeout=15)
    r.raise_for_status()
    data = r.json()

    results = []
    for item in data.get("organic_results", [])[:num]:
        results.append({
            "title": item.get("title"),
            "link": item.get("link"),
            "snippet": item.get("snippet"),
        })
    return results


# --- Fallback search using Wikipedia ---
try:
    import wikipedia
except ImportError:
    wikipedia = None


def wiki_quick(query):
    """Quick fallback search using Wikipedia"""
    if not wikipedia:
        return []
    try:
        page = wikipedia.page(query)
        return [{"title": page.title, "link": page.url, "snippet": page.summary}]
    except Exception:
        return []
