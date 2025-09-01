import requests
from bs4 import BeautifulSoup
import re

# URL du produit sur Books to Scrape (par exemple, "A Light in the Attic")
url = 'https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html'

# Envoi de la requête HTTP pour récupérer la page
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

# Récupération des avis (adaptez cette partie selon la structure du site)
# Books to Scrape ne contient pas de vrais avis, mais si vous utilisiez un autre site, vous devrez peut-être 
# ajuster cette partie pour cibler les balises contenant les informations sur les avis.
reviews = soup.find_all('div', class_='product_pod')  # Modifiez le sélecteur en fonction du site réel

# Liste pour stocker les avis extraits
clean_reviews = []

# Extraction des 5 premiers avis
for review in reviews[:5]:
    try:
        # Nom du client (pour cet exemple, on va imaginer qu'il est dans un champ 'h3' ou autre)
        client_name = review.find('h3').text.strip() if review.find('h3') else 'Nom inconnu'
        
        # Note du produit (exemple: une note en étoiles)
        rating = review.find('p', class_='star-rating')['class'][1]  # Exemple d'extraction du rating

        # Commentaire (supposons qu'il soit dans une balise <p>)
        comment = review.find('p').text.strip() if review.find('p') else 'Aucun commentaire'
        
        # Nettoyage des données (espaces inutiles et caractères spéciaux)
        comment_cleaned = re.sub(r'\s+', ' ', comment)  # Remplacer les espaces multiples par un seul espace
        client_name_cleaned = re.sub(r'\s+', ' ', client_name)
        rating_cleaned = re.sub(r'\s+', ' ', rating)
        
        # Stockage de l'avis nettoyé dans la liste
        clean_reviews.append({
            'Nom du client': client_name_cleaned,
            'Note': rating_cleaned,
            'Commentaire': comment_cleaned
        })
    except AttributeError:
        # Si des éléments sont manquants, on passe au suivant
        continue

# Affichage des avis extraits
for i, review in enumerate(clean_reviews):
    print(f"Avis {i+1}:")
    print(f"Nom du client: {review['Nom du client']}")
    print(f"Note: {review['Note']}")
    print(f"Commentaire: {review['Commentaire']}\n")