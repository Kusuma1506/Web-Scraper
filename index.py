import requests
from bs4 import BeautifulSoup

def scrape_headlines(url, selector="h2"):
    response = requests.get(url)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    elements = soup.select(selector)

    headlines = [el.get_text(strip=True) for el in elements]
    return headlines

def save_to_txt(headlines, filename="headlines.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        for h in headlines:
            f.write(h + "\n")

if _name_ == "_main_":
    # Example target site (replace with your desired news URL)
    url = "https://news.ycombinator.com/"
    selector = ".titleline a"   # CSS selector for HN headlines

    headlines = scrape_headlines(url, selector)
    save_to_txt(headlines)
    print(f"Saved {len(headlines)} headlines to headlines.txt")