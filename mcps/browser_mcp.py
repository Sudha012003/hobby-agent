# mcps/browser_mcp.py

import requests

from bs4 import BeautifulSoup

def fetch_celebrity_text(name):

    try:

        # -----------------------------------
        # Wikipedia Search API
        # -----------------------------------

        search_url = (
            "https://en.wikipedia.org/w/api.php"
        )

        params = {

            "action": "query",

            "list": "search",

            "srsearch": name,

            "format": "json"
        }

        headers = {

            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(

            search_url,

            params=params,

            headers=headers,

            timeout=10
        )

        if response.status_code != 200:

            return ""

        data = response.json()

        results = data.get(

            "query",
            {}

        ).get(

            "search",
            []
        )

        if not results:

            return ""

        # -----------------------------------
        # Get Wikipedia URL
        # -----------------------------------

        title = results[0]["title"]

        wiki_url = (

            "https://en.wikipedia.org/wiki/"
            f"{title.replace(' ', '_')}"
        )

        print("\nWikipedia URL:")
        print(wiki_url)

        # -----------------------------------
        # Fetch Wikipedia Page
        # -----------------------------------

        page_response = requests.get(

            wiki_url,

            headers=headers,

            timeout=10
        )

        soup = BeautifulSoup(

            page_response.text,

            "html.parser"
        )

        paragraphs = soup.find_all("p")

        # -----------------------------------
        # Hobby Keywords
        # -----------------------------------

        keywords = [

            "hobby",
            "hobbies",
            "interest",
            "interests",
            "likes",
            "enjoys",
            "loves",
            "passion",
            "favorite",
            "travel",
            "music",
            "fitness",
            "football",
            "gaming",
            "reading",
            "sports",
            "painting",
            "yoga",
            "meditation",
            "golf",
            "fashion"
        ]

        filtered_lines = []

        # -----------------------------------
        # Filter Relevant Sentences
        # -----------------------------------

        for p in paragraphs:

            para_text = p.get_text()

            sentences = para_text.split(".")

            for line in sentences:

                if any(

                    word.lower() in line.lower()

                    for word in keywords
                ):

                    filtered_lines.append(

                        line.strip()
                    )

        return "\n".join(filtered_lines)

    except Exception as e:

        print("\nError:", e)

        return ""