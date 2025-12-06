import requests
from bs4 import BeautifulSoup
import csv
import json
import time
from urllib.robotparser import RobotFileParser

# ---------------------------------------------------
# Configuration
# ---------------------------------------------------
NEWS_SOURCES = {
    "NDTV": "https://www.ndtv.com/latest",
    "BBC": "https://www.bbc.com/news",
    "HINDUSTAN_TIMES": "https://www.hindustantimes.com/latest-news"
}

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; HeadlineScraper/1.0)"}
DELAY = 2  # seconds between requests


# ---------------------------------------------------
# Robots.txt Check
# ---------------------------------------------------
def is_allowed(url):
    base = url.split("/")[0] + "//" + url.split("/")[2]
    robots_url = base + "/robots.txt"
    rp = RobotFileParser()
    rp.set_url(robots_url)

    try:
        rp.read()
        return rp.can_fetch("*", url)
    except:
        return True  # If robots fails, be safe but allow


# ---------------------------------------------------
# Scraper
# ---------------------------------------------------
def fetch_headlines(url, keyword=None):
    headlines = []

    if not is_allowed(url):
        print(f"❌ Access to {url} blocked by robots.txt")
        return headlines

    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
    except Exception as e:
        print(f"❌ Request failed for {url}: {e}")
        return headlines

    soup = BeautifulSoup(response.text, "html.parser")

    for tag in soup.find_all("a"):
        title = tag.get_text(strip=True)
        link = tag.get("href")

        # Skip empty or invalid entries
        if not title or not link:
            continue

        # Convert relative URL to absolute
        if link.startswith("/"):
            link = url.split("/")[0] + "//" + url.split("/")[2] + link

        # Time (if available)
        time_tag = tag.find_parent().find("time") if tag.find_parent() else None
        published_time = time_tag.get("datetime") if time_tag and time_tag.get("datetime") else "N/A"

        # Keyword filter (optional)
        if keyword and keyword.lower() not in title.lower():
            continue

        headlines.append({
            "title": title,
            "url": link,
            "time": published_time
        })

    return headlines


# ---------------------------------------------------
# Save Results
# ---------------------------------------------------
def save_to_csv(data, filename="headlines.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["title", "url", "time"])
        writer.writeheader()
        writer.writerows(data)
    print(f"📌 Saved {len(data)} headlines → {filename}")


def save_to_json(data, filename="headlines.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print(f"📌 Saved {len(data)} headlines → {filename}")


# ---------------------------------------------------
# Main Runner
# ---------------------------------------------------
def scrape_news(keyword=None, save_format="csv"):
    all_headlines = []

    for name, url in NEWS_SOURCES.items():
        print(f"\n🔍 Fetching from {name}...")
        headlines = fetch_headlines(url, keyword)
        print(f"✓ Found {len(headlines)} headlines")
        all_headlines.extend(headlines)

        time.sleep(DELAY)  # Respectful scraping

    if save_format == "csv":
        save_to_csv(all_headlines)
    else:
        save_to_json(all_headlines)


# ---------------------------------------------------
# EXECUTE SCRAPER
# ---------------------------------------------------
if __name__ == "__main__":
    scrape_news(keyword=None, save_format="csv")  
    # keyword example: scrape_news(keyword="sport")
    # save json: scrape_news(save_format="json")
