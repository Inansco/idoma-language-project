import requests
from bs4 import BeautifulSoup

url = "https://en.wikivoyage.org/wiki/Idoma_phrasebook"

response = requests.get(
    url,
    headers={"User-Agent": "IdomaCorpusResearch/0.1 (educational research)"},
    timeout=30
)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

print("PAGE TITLE:")
print(soup.title.get_text(" ", strip=True))

print("\nPOSSIBLE TRANSLATION ENTRIES:")

count = 0

for item in soup.select("dl"):
    text = item.get_text(" | ", strip=True)

    if text:
        print(text[:300])
        count += 1

print("\nTotal definition lists:", count)