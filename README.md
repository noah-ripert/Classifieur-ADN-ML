# 🧬 Classifieur de Séquences ADN (Machine Learning)

### 🎯 Présentation du projet
Ce projet est un **pipeline de bioinformatique** conçu pour classifier des séquences d'ADN à l'aide du **Machine Learning**. Il démontre comment transformer des données génomiques brutes en vecteurs numériques pour entraîner un modèle prédictif.

L'objectif est de distinguer automatiquement différents types de séquences (ex: Humain vs Virus) en se basant sur leurs motifs nucléotidiques.

---

## 🚀 Méthodologie & Fonctionnement

### 1. Prétraitement des données (K-mers)
En génomique, les séquences sont souvent analysées via des **K-mers** (sous-séquences de longueur $k$). 
- Ce projet implémente un découpage de l'ADN en "mots" de 3 lettres (3-mers) se chevauchant.
- Cette approche permet de traiter l'ADN comme un langage, nous permettant d'utiliser des techniques de **Traitement du Langage Naturel (NLP)**.



### 2. Ingénierie des caractéristiques (Feature Engineering)
- **Vectorisation :** Utilisation de `CountVectorizer` (sac de mots) pour convertir les "phrases" de k-mers en vecteurs numériques exploitables par l'IA.
- **Séparation des données :** Le jeu de données est divisé en *Entraînement* et *Test* pour évaluer la capacité de généralisation du modèle.



### 3. Modèle de Machine Learning
- **Algorithme :** Utilisation d'une **Forêt Aléatoire (Random Forest)**, une méthode d'apprentissage d'ensemble robuste et performante pour la classification.
- **Évaluation :** Le modèle calcule un score de précision (accuracy) pour mesurer ses performances.



---

## 🛠️ Technologies utilisées

- **Langage :** Python 3
- **Bibliothèques :** - `Pandas` : Manipulation et analyse de données.
  - `Scikit-learn` : Machine Learning et vectorisation.
  - `NumPy` : Calculs numériques.

---

## 💻 Installation et Utilisation

1. **Cloner le dépôt :**
   ```bash
   git clone [https://github.com/ton-pseudo/Classifieur-ADN-ML.git](https://github.com/ton-pseudo/Classifieur-ADN-ML.git)

```

2. **Installer les dépendances :**
```bash
pip install pandas scikit-learn

```


3. **Générer le jeu de données :**
```bash
python generer_donnees.py

```


4. **Entraîner et tester l'IA :**
```bash
python entrainer_ia.py

```



---

## 📈 Évolutions futures

* **Deep Learning :** Implémentation de réseaux de neurones récurrents (RNN) ou de Transformers pour capturer des motifs plus complexes.
* **Données réelles :** Utilisation de la bibliothèque **Biopython** pour extraire des séquences réelles depuis les bases de données du NCBI.
* **Optimisation :** Recherche d'hyperparamètres (GridSearch) pour améliorer la précision du modèle.

---

## 👤 Auteur

**[Noah]**
*Étudiant en L3 Informatique 