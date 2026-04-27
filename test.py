import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("Vitesse.csv")
print("✅ Tous les modules sont importés avec succès !")

df.columns = df.columns.str.strip()
df["DANGER"] = df["DANGER"].str.strip()
df["DANGER"] = df["DANGER"].map({"TRUE": "Danger", "FALSE": "Safe"})

sns.boxplot(x="DANGER", y="KM/H", data=df)
plt.title("Vitesse selon le niveau de danger")
plt.xlabel("Catégorie")
plt.ylabel("Vitesse (km/h)")
plt.show()