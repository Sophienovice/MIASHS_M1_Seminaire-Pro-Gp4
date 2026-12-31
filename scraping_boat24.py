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
base_url = "https://www.boatshop24.com/boats-for-sale/page-{}/"

results = []
page = 1

while True : 
    url = base_url.format(page)

    # Envoi d'une requête HTTP pour récupérer le contenu de la page
    response = requests.get(url)
    # Si jamais il y a des accents sur les noms des bateaux
    response.encoding = "utf-8"    

    # Vérifier si la page existe
    # Code 200 signifie que la page existe, sinon fin de la pagination
    # Code 200 = OK (page trouvée)
    # La derniere page est 250 (le 31/12/2026). Dans l'onglet Network, la page 251 renvoie un vrai statut HTTP 404. 
    if response.status_code != 200:
        # Fin de la pagination
        print("l'URL n'existe pas, fin de la pagination.")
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
    
    print(f"Page {page} traitée. Pause avant la page suivante.")
    # Attendre avant de continuer
    time.sleep(5)
    
    page += 1
    









"""
 Écriture dans un fichier CSV
"""


