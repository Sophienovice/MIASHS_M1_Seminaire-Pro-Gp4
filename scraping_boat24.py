# Installer BeautifulSoup
# pip install beautifulsoup4

# Bibliothèque pour envoyer des requêtes HTTP (aller chercher une page web)
import requests
# Bibliothèque pour analyser et parcourir le HTML
from bs4 import BeautifulSoup
# Bibliothèque pour écrire dans un fichier CSV
import csv
# Bibliothèque pour gérer les délais d'attente
import time


# URL de base du site
base_url = "https://www.boat24.com/fr/bateauxdoccasion/?page={}"

results = []
page_url = 0


while True : 
    url = base_url.format(page_url)
    num_page = (page_url // 20) + 1

    # Envoi d'une requête HTTP pour récupérer le contenu de la page
    response = requests.get(url)
    # Si jamais il y a des accents sur les noms des bateaux
    response.encoding = "utf-8"    

    # Vérifier si la page existe
    # Code 200 signifie que la page existe, sinon erreur pendant le scraping.
    # Code 200 = OK (page trouvée)
    if response.status_code != 200:
        print(f"Erreur HTTP {response.status_code}, arrêt du script.")
        break  


    # Parser le contenu HTML
    # Permet de lire et de comprendre la structure du HTML : les balises, les attributs, les titres, les paragraphes, etc.
    soup = BeautifulSoup(response.text, 'html.parser')


    """
    Les codes pour récuperer les infos choisies sur une page commencent ici
    """







    """
    Fin des codes pour récuperer les infos sur une page.
    """
    
    
    # Vérifier s'il existe un bouton "Next"
    next_page = soup.find("a", class_="pagination__next")
    
    if not next_page:
        print(f"Fin de la pagination (Page {num_page}). Fin du scraping.")
        break
    
    else:
        # Attendre avant de continuer
        print(f"Page {num_page} traitée. Pause avant la suivante...")
        time.sleep(5)

        page_url += 20
    
    
    









"""
 Écriture dans un fichier CSV
"""


