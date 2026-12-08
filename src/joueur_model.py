import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, plot_tree
from src.config import DATA, OUTPUTS

def run():
    df = pd.read_csv(DATA / "joueur.csv")
    X, y = df.drop(columns="jouer"), df["jouer"]
    X_encoded = pd.get_dummies(X, dtype=int)
    model = DecisionTreeClassifier(max_depth=4, random_state=42)
    model.fit(X_encoded, y)
    print(f"Training accuracy: {model.score(X_encoded, y):.3f}")
    plt.figure(figsize=(18, 9))
    plot_tree(model, feature_names=X_encoded.columns, class_names=model.classes_, filled=True, rounded=True)
    plt.tight_layout(); plt.savefig(OUTPUTS / "joueur_tree.png", dpi=180); plt.close()
    return model

if __name__ == "__main__": run()
