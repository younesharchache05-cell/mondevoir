# Ce fichier gère uniquement l'association directe entre un Client et un Article.

class Article:
    def __init__(self, id_article, nom, prix):
        self.id_article = id_article
        self.nom = nom
        self.prix = prix
        self.proprietaire_id = None  # ID du client qui l'achète
        self.est_vendu = False

def enregistrer_achat(client, article):
    """
    Lie directement un article à un client.
    Respecte la règle : un article ne peut être acheté que par un seul client.
    """
    if article.est_vendu:
        raise ValueError(f"L'article '{article.nom}' est déjà acheté par un autre client.")
    
    # Association directe sans table 'achat' intermédiaire
    article.proprietaire_id = client.id_client
    article.est_vendu = True
    client.article_achete = article
    
    print(f"Succès : {client.nom} a acheté l'article '{article.nom}'.")

# Exemple d'utilisation basique
if __name__ == "__main__":
    from client import Client
    
    c1 = Client(1, "Bob", "bob@email.com")
    a1 = Article(101, "Ordinateur", 1200)
    
    enregistrer_achat(c1, a1)
    print(c1)