import pandas as pd

# Création d'un mini-jeu de données
donnees = {
    'sequence': [
        'ATATATATGC', 'ATATGCATAT', 'ATATATGGCC', 'ATGCATATAT', # Classe 0 (Humain)
        'GCGCGCATGC', 'GCGCGTGCGC', 'GCGCGCGCGC', 'GCTATAGCGC'  # Classe 1 (Virus)
    ],
    'cible': [0, 0, 0, 0, 1, 1, 1, 1]
}

df = pd.DataFrame(donnees)
df.to_csv('donnees_adn.csv', index=False)
print("Étape 1 terminée : Fichier 'donnees_adn.csv' créé !")