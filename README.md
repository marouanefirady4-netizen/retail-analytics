# Retail Analytics - 
## Description
Ce projet analyse les ventes d'une boutique en ligne et fournit :

- **KPIs** : chiffre d'affaires total, ventes par produit, top clients, produit le plus rentable
- **Graphiques** :
  - Ventes par produit
  - Évolution du chiffre d'affaires par mois
  - Top clients
  - Chiffre d'affaires par produit dans le temps
  - Répartition clients réguliers vs occasionnels
- **Prédiction** du chiffre d'affaires du mois prochain avec régression linéaire

Le projet est écrit en **Python**, avec **Pandas**, **Matplotlib** et **Scikit-learn**.

---

## Structure du projet
retail-analytics/
├── src/
│ └── analyse.py # Script principal pour analyser les ventes, générer graphiques et prédictions
├── data/
│ └── ventes.csv # Données de ventes avec date, client, produit, quantité, prix
├── README.md # Ce fichier explicatif

## Installation et lancement

1. Assurez-vous d'avoir Python 3.13+ installé.
2. Installer les packages nécessaires :

```bash
pip install pandas matplotlib scikit-learn numpy

## Lancer le script principal : python src/analyse.py

Résultats

Le script affiche dans le terminal :

Chiffre d'affaires total

Ventes par produit

Top clients

Produit le plus rentable

Il génère plusieurs graphiques :

Ventes par produit

Évolution du CA par mois

Top clients

CA par produit dans le temps

Clients réguliers vs occasionnels

Il effectue une prédiction du chiffre d’affaires du mois prochain.