import requests
import json
from bs4 import BeautifulSoup

# URL du site à scraper
url = "https://la-philosophie.com/phrases-philosophiques"

# Envoi de la requête avec un User-Agent pour éviter les blocages
headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)

# Vérification du statut de la requête 
if response.status_code == 200:
    print("Scraping réussi !")
else:
    print("Erreur lors de l'accès au site")
    exit()

# Parser le HTML
soup = BeautifulSoup(response.text, "html.parser")

# Trouver toutes les citations dans les balises <li>
quotes = soup.find_all("li")

# Liste pour stocker les citations
quotes_list = []

# Extraction des 10 premières citations
for i, quote in enumerate(quotes[:10]):  
    author_tag = quote.find("strong")  # Récupérer l’auteur
    if author_tag:
        author = author_tag.text.strip()
        text = quote.text.replace(author + ":", "").strip()  # Supprimer l’auteur du texte
        quotes_list.append({"author": author, "quote": text})  # Ajouter à la liste

# Écriture dans un fichier JSON
with open("citations.json", "w", encoding="utf-8") as json_file:
    json.dump(quotes_list, json_file, indent=4, ensure_ascii=False)

print("Citations enregistrées dans citations.json ")