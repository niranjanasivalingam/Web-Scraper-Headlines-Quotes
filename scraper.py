
import requests
import json
import time
from collections import Counter
from bs4 import BeautifulSoup

# Website details
BASE_URL = "https://quotes.toscrape.com/"

HEADERS = {
    "User-Agent": "StudentLearningProject/1.0"
}


# Function to scrape quotes
def scrape():

    url = BASE_URL
    data = []

    while url:

        print("Scraping:", url)

        # Error handling
        try:
            response = requests.get(
                url,
                headers=HEADERS,
                timeout=10
            )
            response.raise_for_status()

        except requests.RequestException as error:
            print("Error while scraping:", error)
            break

        # Read website HTML
        soup = BeautifulSoup(response.text, "html.parser")

        # Extract quotes
        quotes = soup.select("div.quote")

        for q in quotes:

            text = q.select_one("span.text")
            author = q.select_one("small.author")
            tags = q.select("a.tag")

            if text and author:

                quote_data = {
                    "text": text.get_text(strip=True),
                    "author": author.get_text(strip=True),
                    "tags": [
                        tag.get_text(strip=True)
                        for tag in tags
                    ]
                }

                data.append(quote_data)

        # Find next page
        next_page = soup.select_one("li.next a")

        if next_page:
            url = BASE_URL.rstrip("/") + next_page["href"]
            time.sleep(1)

        else:
            url = None

    return data


# Main program
if __name__ == "__main__":

    quotes = scrape()

    # Save JSON file
    with open("quotes.json", "w", encoding="utf-8") as f:
        json.dump(quotes, f, indent=2, ensure_ascii=False)

    # Save TXT file
    with open("quotes.txt", "w", encoding="utf-8") as f:

        for quote in quotes:

            f.write("Quote: " + quote["text"] + "\n")
            f.write("Author: " + quote["author"] + "\n")
            f.write("Tags: " + ", ".join(quote["tags"]) + "\n")
            f.write("-" * 50 + "\n")

    # Summary statistics
    print("\n--- Scraping Summary ---")

    print("Total quotes:", len(quotes))

    author_counts = Counter(q["author"] for q in quotes)
    tag_counts = Counter(
        tag for q in quotes for tag in q["tags"]
    )

    if author_counts:
        print("Most quoted author:", author_counts.most_common(1)[0][0])

    if tag_counts:
        print("Most common tag:", tag_counts.most_common(1)[0][0])

    print("\nJSON file saved!")
    print("TXT file saved!")
