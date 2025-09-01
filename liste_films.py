import requests
from bs4 import BeautifulSoup
import json

url = "https://www.imdb.com/chart/top/"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
    table = soup.find('tbody', class_='lister-list')
    if table:
        films = []
        rows = table.find_all('tr')[:10]
        for row in rows:
            title_column = row.find('td', class_='titleColumn')
            if title_column:
                title = title_column.a.text
                year = title_column.span.text.strip('()')
                rating_column = row.find('td', class_='imdbRating')
                if rating_column and rating_column.strong:
                    rating = rating_column.strong.text
                    films.append({'Titre': title, 'Année': year, 'Note IMDb': rating})
        
        # Enregistrement des données dans un fichier JSON
        with open('films.json', 'w', encoding='utf-8') as json_file:
            json.dump(films, json_file, ensure_ascii=False, indent=4)
        
        print("Les informations des films ont été enregistrées dans 'films.json'.")
    else:
        print("Le tableau des films n'a pas été trouvé.")
else:
    print(f"Erreur HTTP. Statut : {response.status_code}")