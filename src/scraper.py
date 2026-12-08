import pandas as pd
import requests
from bs4 import BeautifulSoup

url = "https://www.scrapethissite.com/pages/simple/"
response = requests.get(url, timeout=15)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")
rows = []

for card in soup.select(".country"):
    rows.append({
        "country": card.select_one(".country-name").get_text(strip=True),
        "capital": card.select_one(".country-capital").get_text(strip=True),
        "population": int(card.select_one(".country-population").get_text(strip=True)),
        "area_km2": float(card.select_one(".country-area").get_text(strip=True)),
    })

df = pd.DataFrame(rows)
print(df.head())
print("Total rows:", len(df))

df = df.drop_duplicates().dropna(subset=["country"])
df.to_csv("data/countries_data.csv", index=False, encoding="utf-8")
print("Saved to data/countries_data.csv")

