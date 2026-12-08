# Projet de Gestion Clients et Articles

## Description
Ce projet Python basique permet de gérer des clients et les articles qu'ils achètent. 

## Règles de gestion spécifiques
Conformément aux règles du projet :
- Nous travaillons **uniquement** avec les entités (tables) `Client` et `Article`.
- La table `Achat` est **exclue** du modèle de données.
- Un article est acheté par un **seul et unique client** (relation directe 1-vers-1).

## Structure
- `client.py` : Définit la classe Client.
- `achat.py` : Gère l'action d'achat (lien direct Client-Article sans table intermédiaire).
- `index.html` : Interface web basique de présentation.

## Utilisation
Exécutez les scripts Python pour tester les interactions, ou ouvrez `index.html` dans un navigateur.
#Commentaire pour branche Dev