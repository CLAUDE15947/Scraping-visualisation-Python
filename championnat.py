import requests
from bs4 import BeautifulSoup
import csv

# URL du site avec le classement (ex: Ligue 1 sur L'Équipe)
url = "https://www.lequipe.fr/Football/ligue-1/page-classement-equipes/general"

# Récupération de la page HTML
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# Initialisation de la liste pour stocker les équipes
teams = []

# Sélection des 10 premières équipes dans la table (à adapter selon le site)
for row in soup.select("table tbody tr")[:10]:  
    cols = row.find_all("td")

    if len(cols) > 5:  # Vérifier qu'il y a assez de données
        team_name = cols[1].text.strip()  # Nom de l’équipe
        points = cols[2].text.strip()  # Points
        victories = cols[3].text.strip()  # Victoires
        defeats = cols[5].text.strip()  # Défaites (ajuster selon le site)

        teams.append([team_name, points, victories, defeats])

# Affichage des résultats sous forme de tableau simple
print("Classement des 10 premières équipes :")
print("-------------------------------------------------")
print(f"{'Équipe':<20} {'Points':<7} {'Victoires':<10} {'Défaites'}")
print("-------------------------------------------------")

for team in teams:
    print(f"{team[0]:<20} {team[1]:<7} {team[2]:<10} {team[3]}")

# Enregistrement des résultats dans un fichier CSV
csv_filename = "classement_championnat.csv"
with open(csv_filename, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Équipe", "Points", "Victoires", "Défaites"])
    writer.writerows(teams)

print(f"\n Les données ont été enregistrées dans {csv_filename}")