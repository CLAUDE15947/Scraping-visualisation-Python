import requests
from bs4 import BeautifulSoup

# URL du site à scraper
url = "http://quotes.toscrape.com/"

# Envoi de la requête et récupération du contenu HTML
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# Extraction des 10 premières citations et de leurs auteurs
quotes_data = soup.find_all("div", class_="quote")[:10]

# Affichage des résultats
print("\n **Liste des 10 premières citations et auteurs :**\n")
for i, quote in enumerate(quotes_data, 1):
    citation = quote.find("span", class_="text").text.strip()
    auteur = quote.find("small", class_="author").text.strip()
    print(f"{i}. \"{citation}\" - {auteur}")