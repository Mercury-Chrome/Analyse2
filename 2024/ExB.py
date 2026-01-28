# -*- coding: utf-8 -*-
import numpy as np
import matplotlib.pyplot as plt

## Exercice 1 - Importer les données du document ’polynomial.txt’ dans une matrice.
data = np.loadtxt("polynomial.txt")





## Exercice 2 - Calculer les régressions de degré 2, 3 et 4.
# 1. Chargement des données
x, y = data[:, 0], data[:, 1]





## Exercice 3 - Afficher les régressions ainsi que les données sur un même graphique.
# 1. Création de l'échantillonnage
x = data[:, 0]  # Colonne 1 : longueurs
y = data[:, 1]   # Colonne 2 : largeurs

# 2. Configuration du graphique
plt.figure(1)
plt.plot(x, y, 'o', markersize=5, label=r'Largeur = $f(Longueur)$')

t = np.linspace(-2, 3, 100)
for i in range(2, 4 + 1):
    f = np.poly1d(list(np.polyfit(x, y, deg=i)))
    plt.plot(t, f(t), '-', label=f'Régressions de degré {i}')

# 3. Personnalisation avancée
plt.title("Les régressions ainsi que les données brutes", fontsize=14, pad=15)
plt.xlabel('x', fontsize=12)  # Unité ajoutée
plt.ylabel('y', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.4)


# Affichage
plt.legend()
plt.show()





## Exercice 4 - Calculer les erreurs au sens des moindres carrés pour chaque
## régression et les afficher à l’aide de la fonction print.
for i in [2, 3, 4]:
    # Prédictions du modèle
    P = np.poly1d( list(np.polyfit(x, y, deg=i)) )
    largeurs_predites = P(x)

    # Calcul des résidus
    residus = np.abs(y - largeurs_predites)

    somme = np.sum(residus * residus)

    print(f"Degré {i}, Le résidus : {somme}")





## Exercice 5 - Afficher votre réponse à la question suivante :
## Quelle est la régression la plus pertinente ? Pourquoi ?
print("La régression la plus pertinente et la régression de degré 4, car c'est le résidus le plus petit")
