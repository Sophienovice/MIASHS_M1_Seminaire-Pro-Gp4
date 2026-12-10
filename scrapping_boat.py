# Bibliothèque pour envoyer des requêtes HTTP (aller chercher une page web)
import requests# Bibliothèque pour analyser et parcourir le HTML
from bs4 import BeautifulSoup

# URL du site de test
url = "https://www.boat24.com/fr/bateauxdoccasion/?cat=2"
# Envoi d'une requête HTTP pour récupérer le contenu de la page
response = requests.get(url)   

# Contenu HTML brut de la page
html = response.text              

# Création d'un objet BeautifulSoup pour analyser le HTML
# "html.parser" indique le moteur d'analyse utilisé
soup = BeautifulSoup(html, "html.parser")