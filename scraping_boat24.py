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



"""##########################################
                                    Variables
##########################################"""
# URL de base du site
base_url = "https://www.boat24.com/fr/bateauxdoccasion/?page={}"
# p.1 : page_url=0 ; p.2 : page_url=20 ; p.3 : page_url=40 ...
page_url = 0
results = []
visited = set()



"""##########################################
                                    Fonctions
##########################################"""

#Télécharge une page et renvoie son soup, ou None en cas d'erreur.
def get_soup(url):
    #Abandone si le site envoie rien pendant 30 seconds. (Bloqué par le site possible)
    try:
        response = requests.get(url, timeout=30) 
    except requests.RequestException as erreur:
        print(f"Erreur de connexion : {erreur}")
        return None

    # Si jamais il y a des accents sur les noms des bateaux
    response.encoding = "utf-8"

    # Vérifier si la page existe
    # Code 200 signifie que la page existe, sinon erreur pendant le scraping.
    # Code 200 = OK (page trouvée)
    if response.status_code != 200:
        print(f"Erreur HTTP {response.status_code} : {url}")
        return None

    # Parser le contenu HTML
    return BeautifulSoup(response.text, "html.parser")


#Renvoie les liens des bateaux d'une page de recherche.
def get_boat_links(soup):    
    links = []
    for a in soup.find_all("a", href=True):
        link = a["href"]
        
        # Toutes les pages de bateaux contiennent "/detail/" dans leur url
        if "/detail/" in link:
            links.append(link)
    return links





"""##########################################
                                    Scraping
##########################################"""


while True : 
    url = base_url.format(page_url)
    num_page = (page_url // 20) + 1

    soup = get_soup(url)
    if soup is None :
        print("Page de recherche inaccessible, arrêt du script.")
        break


    #Récupérer les liens des bateaux de cette page
    links = get_boat_links(soup)

    #Ouvrir la page de chaque bateau
    for link in links:
        #Exclude les doublons
        if link in visited:
            continue
        visited.add(link)

        soup_boat = get_soup(link)

        # Si un bateau pose problème, on passe au suivant
        if soup_boat is None:
            continue
        
        
        """
        Les codes pour récuperer les infos choisies sur une page commencent ici.
        (Reste dans le loop "for link in links")
        """







        """
        Fin des codes pour récuperer les infos sur une page.
        """

    
    
    # Vérifier s'il existe un bouton "Next"
    next_page = soup.find(class_="pagination__next")
    
    if not next_page:
        print(f"Fin de la pagination (Page {num_page}). Fin du scraping.")
        break
    
    else:
        # Attendre avant de continuer
        print(f"Page {num_page} traitée. Pause avant la suivante...")
        time.sleep(5)

        page_url += 20

print(f"{len(results)} bateaux récupérés.")
    
    



"""
 Écriture dans un fichier CSV
"""


