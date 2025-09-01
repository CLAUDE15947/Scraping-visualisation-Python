import requests
url ="https://www.lemonde.fr/"
response=requests.get(url)

if  response.status_code==200:
    print("requete reussie")
    html_content=response.text
else:
    print(f"erreur{response.status_code}")

from bs4 import BeautifulSoup
from urllib.parse import urljoin

soup = BeautifulSoup(response.text, "html.parser")

titres = soup.find_all('h3')
url_titres = None  # Initialisation avec une valeur par défaut

for titre in titres:
    lien = titre.find('a')
    if lien:
        titre_texte = lien.get_text(strip=True)
        url_article = lien.get('href')
        url_titres = urljoin(base_url, url_article)
        print(f"{titre_texte} : {url_titres}")
    else:
        print(f"{titre.get_text(strip=True)} : Aucun lien trouvé")

if not titres:
    print("Aucun titre trouvé")