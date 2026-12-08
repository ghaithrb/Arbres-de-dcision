import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from src.config import DATA, OUTPUTS

def run():
    df = pd.read_csv(DATA / "kyphosis.csv")
    X, y = df.drop(columns="Kyphosis"), df["Kyphosis"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.30, random_state=42, stratify=y)
    model = DecisionTreeClassifier(max_depth=4, random_state=42, class_weight="balanced")
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    print(f"Accuracy: {accuracy_score(y_test, pred):.3f}")
    print("Confusion matrix:\n", confusion_matrix(y_test, pred))
    print(classification_report(y_test, pred, zero_division=0))
    plt.figure(figsize=(16, 8))
    plot_tree(model, feature_names=X.columns, class_names=model.classes_, filled=True, rounded=True)
    plt.tight_layout(); plt.savefig(OUTPUTS / "kyphosis_tree.png", dpi=180); plt.close()
    return model

if __name__ == "__main__": run()
