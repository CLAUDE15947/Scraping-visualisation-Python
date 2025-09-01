from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Chemin du WebDriver (ex: chromedriver.exe pour Chrome)
driver_path = "chemin/vers/chromedriver"

# Ouvrir un navigateur avec Selenium
driver = webdriver.Chrome(driver_path)

# Accéder à Google Trends
driver.get("https://trends.google.com/trends/")

# Attendre le chargement de la page
time.sleep(3)

# Trouver la barre de recherche et entrer un mot-clé
search_box = driver.find_element(By.XPATH, '//input[@class="search-box"]')
search_box.send_keys("Intelligence Artificielle")
search_box.send_keys(Keys.RETURN)

# Attendre le chargement des résultats
time.sleep(5)

# Extraire les tendances
trend_elements = driver.find_elements(By.XPATH, '//div[@class="title-text"]')

print("🔍 Résultats Google Trends :")
for trend in trend_elements[:5]:  # Afficher les 5 premières tendances
    print("-", trend.text)

# Fermer le navigateur
driver.quit()