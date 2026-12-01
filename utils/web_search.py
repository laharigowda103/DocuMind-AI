
import requests
from urllib.parse import quote


def search_wikipedia(query, max_results=5):

    results = []

    headers = {
        "User-Agent": "DocuMindAI/1.0 (student project)"
    }

    try:

        search_url = "https://en.wikipedia.org/w/api.php"

        params = {
            "action": "query",
            "list": "search",
            "srsearch": query,
            "format": "json",
            "srlimit": max_results
        }

        response = requests.get(
            search_url,
            params=params,
            headers=headers,
            timeout=15
        )

        response.raise_for_status()

        articles = response.json().get(
            "query", {}
        ).get("search", [])

        for article in articles:

            title = article["title"]

            extract_params = {
                "action": "query",
                "prop": "extracts",
                "explaintext": True,
                "exsectionformat": "plain",
                "titles": title,
                "format": "json"
            }

            extract_response = requests.get(
                search_url,
                params=extract_params,
                headers=headers,
                timeout=15
            )

            extract_response.raise_for_status()

            pages = extract_response.json().get(
                "query", {}
            ).get("pages", {})

            for page in pages.values():

                text = page.get("extract", "")

                if text.strip():

                    results.append({
                        "title": title,
                        "body": text[:6000],
                        "url": (
                            "https://en.wikipedia.org/wiki/"
                            + quote(title.replace(" ", "_"))
                        )
                    })

        print("Wikipedia articles retrieved:", len(results))

    except Exception as error:

        print("Wikipedia search error:", repr(error))

    return results


def search_web(query, max_results=5):

    return search_wikipedia(query, max_results)
