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

Les captures originales extraites du document Word sont conservées dans `docs/screenshots/`. Elles montrent l'import des bibliothèques, la préparation des données, l'entraînement et les arbres obtenus.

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

## Licence

MIT.
