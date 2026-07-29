import requests
from bs4 import BeautifulSoup
website = input("Skriv en hjemmeside: ")
response = requests.get(website)
if website.startswith("https://"):
    print("✅ HTTPS bruges")
else:
    print("❌ Hjemmesiden bruger ikke HTTPS")
soup = BeautifulSoup(response.text, "html.parser")
canonical = soup.find("link", rel="canonical")

if canonical:
    print("✅ Canonical URL fundet")
else:
    print("❌ Canonical URL mangler")
print("Titel:", soup.title.text)
h1 = soup.find("h1")
if h1:
    print("✅ H1 fundet")
    print("H1:", h1.get_text(strip=True))
else:
    print("❌ H1 mangler")
h1_tags = soup.find_all("h1")

print("Antal H1-tags:", len(h1_tags))

if len(h1_tags) == 1:
    print("✅ Siden har præcis én H1")
elif len(h1_tags) == 0:
    print("❌ Siden mangler en H1")
else:
    print(f"⚠️ Siden har {len(h1_tags)} H1-tags")
images = soup.find_all("img")
print("Antal billeder:", len(images))
images_without_alt = 0

for image in images:
    alt_text = image.get("alt", "").strip()

    if not alt_text:
        images_without_alt += 1

print("Billeder uden alt-tekst:", images_without_alt)
if images_without_alt == 0:
    print("✅ Alle billeder har alt-tekst")
else:
    print(f"❌ {images_without_alt} billeder mangler alt-tekst")
meta_description = soup.find("meta", attrs={"name": "description"})

if meta_description:
    description = meta_description.get("content", "")
    print("Meta description:", description)
else:
    print("Meta description: Mangler")
if meta_description:
    print("✅ Meta description fundet")
else:
    print("❌ Meta description mangler")
links = soup.find_all("a")
print("Antal links:", len(links))
working_links = 0
broken_links = 0
for link in links[1:6]:
    link_address = link.get("href")
    link_response = requests.get(link_address)
    
    if link_response.status_code == 200:
        working_links = working_links + 1
    else:
        broken_links = broken_links + 1

        print("Link:", link_address)
        print("Status:", link_response.status_code)
print("Links der virker:", working_links)
print("Døde links:", broken_links)
score = 100
if len(h1_tags) == 0:
    score = score - 20
if images_without_alt > 0:
    score -= 10
print("SEO-score:", score, "/100")
if not meta_description:
    score -= 20

print("SEO-score:", score, "/100")