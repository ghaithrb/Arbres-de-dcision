# Arbres de décision

Projet académique réalisé par **Ghaith Riabi - 3LIRID**. Il reprend les deux exercices du compte rendu et fournit une version propre, reproductible et prête à publier sur GitHub.

## Objectifs

- entraîner un arbre de décision sur le dataset **Kyphosis** ;
- séparer les données en apprentissage (70 %) et test (30 %) ;
- mesurer l'accuracy, afficher la matrice de confusion et le rapport de classification ;
- encoder les variables catégorielles du dataset **Joueur** avec `pandas.get_dummies()` ;
- générer automatiquement les visualisations des arbres.

## Outils utilisés

| Outil | Rôle |
|---|---|
| Python 3.10+ | Langage principal |
| pandas | chargement, nettoyage et encodage des données |
| scikit-learn | séparation, entraînement et évaluation du modèle |
| matplotlib | export des arbres au format PNG |
| Jupyter Notebook | exécution interactive et présentation pédagogique |
| pytest | vérification rapide des schémas des datasets |

## Structure

```text
tp2-arbre-decision/
├── data/                 # kyphosis.csv et joueur.csv
├── docs/screenshots/     # captures originales du compte rendu
├── notebooks/            # notebook Jupyter complet
├── outputs/              # arbres générés après exécution
├── src/                  # code Python réutilisable
├── tests/                # tests des données
├── main.py               # lance les deux exercices
├── requirements.txt
├── .gitignore
└── LICENSE
```

## Installation et exécution

```bash
git clone <URL_DU_REPOSITORY>
cd tp2-arbre-decision
python -m venv .venv
```

Activation sous Windows :

```powershell
.venv\Scripts\activate
```

Activation sous Linux/macOS :

```bash
source .venv/bin/activate
```

Puis :

```bash
pip install -r requirements.txt
python main.py
```

Pour le notebook :

```bash
jupyter notebook notebooks/TP2_arbres_decision.ipynb
```

## Résultats générés

Après `python main.py`, les fichiers suivants sont créés :

- `outputs/kyphosis_tree.png`
- `outputs/joueur_tree.png`

Les scores sont affichés dans le terminal. `random_state=42` rend la séparation et les résultats reproductibles.

## Datasets

- **Kyphosis** : 81 observations, avec la cible `Kyphosis` et les variables `Age`, `Number`, `Start`. Source : jeu `rpart::kyphosis`, redistribué par Rdatasets.
- **Joueur** : version française du petit dataset pédagogique *Play Tennis* (14 observations), incluse pour rendre l'exercice 2 immédiatement exécutable. La cible s'appelle `jouer`.

## Captures du TP

Les captures originales du TP sont conservées dans `docs/screenshots/`.

### Capture 01 — Encodage des variables

Conversion des variables catégorielles en colonnes indicatrices avec `pandas.get_dummies()`.

![Capture 01 : encodage des variables avec pandas](docs/screenshots/capture_01.PNG)

### Capture 02 — Arbre de décision Kyphosis

Visualisation de l'arbre entraîné sur le jeu Kyphosis, avec les seuils de décision et les effectifs de chaque nœud.

![Capture 02 : arbre de décision Kyphosis](docs/screenshots/capture_02.png)

### Capture 03 — Préparation du jeu Kyphosis

Import des bibliothèques, lecture du fichier Kyphosis, sélection des variables explicatives et séparation apprentissage/test.

![Capture 03 : préparation des données Kyphosis](docs/screenshots/capture_03.png)

### Capture 04 — Sélection des variables Joueur

Chargement de `joueur.csv` et séparation des variables explicatives de la cible `Jouer`.

![Capture 04 : chargement et sélection des variables Joueur](docs/screenshots/capture_04.PNG)

### Capture 05 — Entraînement de l'arbre Joueur

Ajustement du classifieur d'arbre de décision sur les variables encodées du jeu Joueur.

![Capture 05 : entraînement de l'arbre Joueur](docs/screenshots/capture_05.PNG)

### Capture 06 — Entraînement de l'arbre Kyphosis

Création du classifieur et entraînement sur les données d'apprentissage Kyphosis.

![Capture 06 : entraînement de l'arbre Kyphosis](docs/screenshots/capture_06.png)

### Capture 07 — Évaluation du modèle Kyphosis

Prédiction sur l'ensemble de test et affichage de la précision obtenue dans cette exécution du notebook.

![Capture 07 : précision du modèle Kyphosis](docs/screenshots/capture_07.png)

### Capture 08 — Arbre de décision Joueur

Visualisation de l'arbre entraîné pour prédire si les conditions sont favorables au jeu.

![Capture 08 : arbre de décision Joueur](docs/screenshots/capture_08.png)

### Capture 09 — Bibliothèques utilisées

Import de pandas et des fonctions de scikit-learn pour séparer les données, entraîner le modèle, l'évaluer et tracer l'arbre.

![Capture 09 : imports des bibliothèques](docs/screenshots/capture_09.png)

## Améliorations apportées

- chemins portables avec `pathlib` ;
- code séparé en modules ;
- limite `max_depth=4` pour un arbre lisible ;
- stratification du dataset Kyphosis ;
- `class_weight="balanced"` pour limiter l'effet du déséquilibre des classes ;
- exports PNG à 180 dpi ;
- tests simples avant publication.

## Auteur

**Ghaith Riabi** - 3LIRID
