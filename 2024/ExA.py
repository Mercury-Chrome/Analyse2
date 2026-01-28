# -*- coding: utf-8 -*-
import numpy as np
import matplotlib.pyplot as plt





## EXERCICE 1 - Importer les données du document ’manchots.txt’ dans
## une matrice. Elle contient les données de la longueur et largeur
## du bec de plusieurs individus d’une espèce de manchots.

# Chargement des données depuis "polynome.txt"
data = np.loadtxt("manchots.txt")  # Charge en une matrice (N, 2)





## Exercice 2 - Tracer les données sur un graphique. On représentera 
## chaque donnée par une croix rouge.
# 1. Création de l'échantillonnage
longueurs = data[:, 0]  # Colonne 1 : longueurs
largeurs = data[:, 1]   # Colonne 2 : largeurs

# 2. Configuration du graphique
plt.figure(1)
plt.plot(longueurs, largeurs, 'o', color='r', marker="x", markersize=5, label=r'Largeur = $f(Longueur)$')

# 3. Personnalisation avancée
plt.title("Relation largeur/longueur du nez des kangourous", fontsize=14, pad=15)
plt.xlabel('Longueur', fontsize=12)
plt.ylabel('Largeur', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.4)





## Exercice 3 - A l’aide d’une fonction Python, faire une 
## régression linéaire sur ces données.
# 1. Calculer la régression: y = a*x + b
a, b = np.polyfit(longueurs, largeurs, deg=1)





## Exercice 4 - Tracer les données et la droite des moindres 
## carrés sur un même graphique.
plt.figure(1)

# 2. Tracer les données
plt.plot(longueurs, a*longueurs + b, 'b', label=f'Régression: y = {a:.2f}x + {b:.2f}')
plt.grid(True)

plt.title("La régression linéaire et les données sur les bec de plusieurs\n individus d'une espèce de manchots.", fontsize=12, pad=15)

# Affichage
plt.legend()
plt.show()





## Exercice 5 - Calculer l’erreur au sens des moindres carrés 
## et l’afficher à l’aide de la fonction print.
# Paramètres de la régression (obtenus précédemment)
pente, intercept = np.polyfit(longueurs, largeurs, deg=1)

# Prédictions du modèle
largeurs_predites = pente * longueurs + intercept

# Calcul des résidus
residus = np.abs(largeurs - largeurs_predites)

somme = np.sum(residus * residus)

print(f"La liste des résidus :\n\t{residus}\n")
print(f"Le résidus : {somme}\n")





## Exercice 6 - Afficher votre réponse à la question suivante : 
## la régression linéaire calculée vous parait-elle pertinente ? Pourquoi ?
print("\
Non, il n'existe pas une forte corrélation entre la longueur\n\
et la largeur du  bec de plusieurs individus d'une espèce de manchots, comme le montrent :\n\
\
Résidus :\n\
   Les résidus calculés (ex: `[1.87765751e-01, -1.20954412e+00, -8.04163874e-01, ... ]`) sont énormement dispersés autour\n\
   de 0 sans tendance claire, ce qui confirme que le modèle linéaire n'est pas adapté.\n\
\n\
Conclusion :\n\
    Les données ne soutiennent pas une relation linéaire forte entre ces deux variables")
