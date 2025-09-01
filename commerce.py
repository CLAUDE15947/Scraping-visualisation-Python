import requests
from bs4 import BeautifulSoup
import re

# URL du produit à scraper (par exemple, un livre spécifique)
url = 'http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html'

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}
response = requests.get(url, headers=headers, timeout=10)
soup = BeautifulSoup(response.text, 'html.parser')

# Extraction des avis clients
reviews = soup.find_all('div', class_='review')  # Remplacer par la bonne classe pour les avis

# Liste pour stocker les données nettoyées
clean_reviews = []

# Extraction des informations pour chaque avis
for review in reviews[:5]:  # Nous voulons récupérer les 5 premiers avis
    try:
        # Nom du client
        client_name = review.find('h3').text.strip()
        
        # Note du client (en supposant que la note soit dans un span ou une autre balise)
        rating = review.find('span', class_='rating').text.strip()
        
        # Commentaire du client
        comment = review.find('p').text.strip()
        
        # Nettoyage des données : suppression des espaces inutiles et des caractères spéciaux
        comment_cleaned = re.sub(r'\s+', ' ', comment)  # Remplacer les espaces multiples par un espace unique
        client_name_cleaned = re.sub(r'\s+', ' ', client_name)  # Nettoyage du nom du client
        rating_cleaned = re.sub(r'\s+', ' ', rating)  # Nettoyage de la note

        # Ajouter l'avis nettoyé à la liste
        clean_reviews.append({
            'Nom du client': client_name_cleaned,
            'Note': rating_cleaned,
            'Commentaire': comment_cleaned
        })
    except AttributeError:
        # Si l'une des informations n'est pas trouvée, passer à l'avis suivant
        continue

# Affichage des 5 premiers avis
for i, review in enumerate(clean_reviews):
    print(f"Avis {i+1}:")
    print(f"Nom du client: {review['Nom du client']}")
    print(f"Note: {review['Note']}")
    print(f"Commentaire: {review['Commentaire']}\n")