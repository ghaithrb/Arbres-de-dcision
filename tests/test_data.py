import pandas as pd

def test_kyphosis_schema():
    df=pd.read_csv("data/kyphosis.csv")
    assert list(df.columns)==["Kyphosis","Age","Number","Start"] and len(df)==81

def test_joueur_schema():
    df=pd.read_csv("data/joueur.csv")
    assert "jouer" in df.columns and len(df)>=10
