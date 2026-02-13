import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import numpy as np


#  Charger les données

df = pd.read_csv("data/ventes.csv")

# Ajouter colonne "total" par vente
df["total"] = df["quantite"] * df["prix"]


#  Affichage des KPI

print("Chiffre d'affaires total :", df["total"].sum())

print("\nVentes par produit :")
print(df.groupby("produit")["total"].sum())

# Top clients
top_client = df.groupby("client")["total"].sum().sort_values(ascending=False)
print("\nTop clients :")
print(top_client)

# Produit le plus rentable
top_produit = df.groupby("produit")["total"].sum().sort_values(ascending=False)
print("\nProduit le plus rentable :")
print(top_produit)


#  Graphique : ventes par produit

ventes_produits = df.groupby("produit")["total"].sum()

plt.figure(figsize=(8,5))
plt.bar(ventes_produits.index, ventes_produits.values, color="skyblue", edgecolor="black")
plt.title("Ventes par produit", fontsize=16, fontweight="bold")
plt.xlabel("Produit")
plt.ylabel("Revenue")
for i, val in enumerate(ventes_produits.values):
    plt.text(i, val + 10, str(val), ha="center")
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.tight_layout()
plt.show()


#  Graphique : évolution du chiffre d'affaires par mois

df['date'] = pd.to_datetime(df['date'])
ca_mensuel = df.resample('ME', on='date')['total'].sum().reset_index()

plt.figure(figsize=(8,5))
plt.plot(ca_mensuel['date'], ca_mensuel['total'], marker='o', linestyle='-', color='mediumseagreen')
plt.title("Évolution du chiffre d'affaires par mois", fontsize=16, fontweight="bold")
plt.xlabel("Mois")
plt.ylabel("Chiffre d'affaires")
plt.grid(True, linestyle='--', alpha=0.5)
for i, val in enumerate(ca_mensuel['total']):
    plt.text(ca_mensuel['date'][i], val + 20, str(val), ha="center")
plt.tight_layout()
plt.show()


#  Graphique : top clients

top_clients_graph = df.groupby("client")["total"].sum().sort_values(ascending=False)

plt.figure(figsize=(8,5))
plt.bar(top_clients_graph.index, top_clients_graph.values, color='salmon', edgecolor='black')
plt.title("Top clients par chiffre d'affaires", fontsize=16, fontweight='bold')
plt.xlabel("Client")
plt.ylabel("Revenue")
for i, val in enumerate(top_clients_graph.values):
    plt.text(i, val + 10, str(val), ha="center")
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.tight_layout()
plt.show()


# Graphique : CA par produit dans le temps

plt.figure(figsize=(10,6))
for produit in df['produit'].unique():
    produit_data = df[df['produit'] == produit].resample('ME', on='date')['total'].sum()
    plt.plot(produit_data.index, produit_data.values, marker='o', label=produit)

plt.title("Chiffre d'affaires par produit dans le temps", fontsize=16, fontweight='bold')
plt.xlabel("Mois")
plt.ylabel("Chiffre d'affaires")
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()


#  Graphique : clients réguliers vs occasionnels

client_counts = df.groupby('client')['date'].count()

regular = client_counts[client_counts > 3].count()
occasional = client_counts[client_counts <= 3].count()

plt.figure(figsize=(6,6))
plt.pie([regular, occasional], labels=['Réguliers', 'Occasionnels'], autopct='%1.1f%%', colors=['mediumseagreen','salmon'])
plt.title("Répartition clients réguliers vs occasionnels", fontsize=16, fontweight='bold')
plt.show()


#  Prédiction : chiffre d'affaires mois prochain

ca_mensuel['month_num'] = range(len(ca_mensuel))

X = ca_mensuel[['month_num']]
y = ca_mensuel['total']

modele = LinearRegression()
modele.fit(X, y)

prochain_mois_num = len(ca_mensuel)
prediction = modele.predict([[prochain_mois_num]])
prochain_mois_nom = (ca_mensuel['date'].max() + pd.DateOffset(months=1)).strftime('%b %Y')

print(f"\nPrévision chiffre d'affaires pour {prochain_mois_nom} : {prediction[0]:.2f}")
