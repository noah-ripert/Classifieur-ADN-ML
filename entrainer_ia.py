import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# 1. Charger les données
df = pd.read_csv('donnees_adn.csv')

# 2. Découper l'ADN en mots (K-mers) de 3 lettres
def decouper_adn(sequence, taille=3):
    return [sequence[i:i+taille].lower() for i in range(len(sequence) - taille + 1)]

df['mots'] = df['sequence'].apply(decouper_adn)
df['phrases'] = df['mots'].apply(lambda x: ' '.join(x))

# 3. Vectorisation (Transformer les mots en nombres)
# C'est la technique du "Bag of Words" utilisée en IA
vectoriseur = CountVectorizer()
X = vectoriseur.fit_transform(df['phrases']).toarray()
y = df['cible']

# 4. Entraînement de l'IA (Forêt Aléatoire)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
modele = RandomForestClassifier(n_estimators=100)
modele.fit(X_train, y_train)

# 5. Résultat
score = modele.score(X_test, y_test)
print(f"Succès ! L'IA a une précision de : {score * 100}%")