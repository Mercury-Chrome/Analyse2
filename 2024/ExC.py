# -*- coding: utf-8 -*-
import numpy as np
import matplotlib.pyplot as plt



# On se propose d'étudier l'évolution du nombre de buses et de campagnols 
# (un rapace et un rongeur des campagnes). Si on note B_k le nombre de buses 
# au mois k et C_k le nombre de (milliers de) campagnols au mois k, on modélise leur évolution de la manière suivante :
# B_k = 0.9 * B_{k-1} + 0.2 * C_{k-1}
# C_k = -0.025 * B_{k-1} + 1.05 * C_{k-1}

# avec B0 = 5 et C0 = 15.



## Exercice 1 - Ecrire puis afficher à l’aide de la fonction print la matrice M telle que pour tout k > 0,
## \mat{A_k}{B_k} = M * \mat{ A_{k-1} }{ B_{k-1} }
# Définition de la matrice M
M = np.array([
    [0.9, 0.2],
    [-0.025, 1.05]
])

print("Matrice M :\n", M)





## Exercice 2 - Calculer puis afficher le nombre de buses et de campagnols aux mois k = 10 et k = 100.
B0, C0 = 5, 15
vecteur = np.array([B0, C0])

def evolution(k):
    """Calcule l'état (B_k, C_k) en élevant M à la puissance k."""
    Mk = np.linalg.matrix_power(M, k)
    return Mk @ vecteur

# Calcul pour k=10 et k=100
k10 = evolution(10)
k100 = evolution(100)

print(f"Mois 10 : B = {k10[0]}, C = {k10[1]} (milliers)")
print(f"Mois 100 : B = {k100[0]}, C = {k100[1]} (milliers)")





## Exercice 3 - Tracer le nombre de buses et de campagnols en fonction 
## de k sur un même graphique pour des valeurs de k entre 0 et 100 ; 
## on pensera à mettre une légende. vecteur = np.array([B0, C0])
# Préparation des données pour k=0 à 100
k_values = np.arange(101)  # 0 à 100 inclus
B = []
C = []

for k in k_values:
    current_state = np.linalg.matrix_power(M, k) @ vecteur
    B.append(current_state[0])
    C.append(current_state[1])

# Tracé du graphique
plt.figure(1, figsize=(10, 6))
plt.plot(k_values, B, label="Buses", color='blue')
plt.plot(k_values, C, label="Campagnols", color='green')

plt.title("Évolution des populations de buses et campagnols")
plt.xlabel("Mois (k)")
plt.ylabel("Population")
plt.grid(True)

plt.legend()
plt.show()





## Exercice 4 - Afficher votre réponse à la question suivante : Comment
## évolue le nombre de buses et de campagnols au cours du temps ?
print("Il écolue de manierer logarithmiquement, et converge vers une valeur")





## Exercice 5 - Reprendre la question 3 avec les données initiales suivantes : B0 = 50 et C0 = 10.
B0, C0 = 50, 10
vecteur = np.array([B0, C0])

# Calcul pour k=10 et k=100
k10 = evolution(10)
k100 = evolution(100)

print(f"Mois 10 : B = {k10[0]}, C = {k10[1]} (milliers)")
print(f"Mois 100 : B = {k100[0]}, C = {k100[1]} (milliers)")

# Préparation des données pour k=0 à 100
k_values = np.arange(101)  # 0 à 100 inclus
B = []
C = []

for k in k_values:
    current_state = np.linalg.matrix_power(M, k) @ vecteur
    B.append(current_state[0])
    C.append(current_state[1])

# Tracé du graphique
plt.figure(2, figsize=(10, 6))
plt.plot(k_values, B, label="Buses", color='blue')
plt.plot(k_values, C, label="Campagnols", color='green')

plt.title("Évolution des populations de buses et campagnols")
plt.xlabel("Mois (k)")
plt.ylabel("Population")
plt.grid(True)

plt.legend()
plt.show()





## Exercice 6 - Afficher votre réponse à la question suivante : Que se passe-t-il dans cette situation ?
print("Je ne sais pas")





## Exercice 7 - Diagonaliser la matrice M et afficher sa diagonalisation dans la console.
M = np.array([[0.9, 0.2], [-0.025, 1.05]])

# Diagonalisation
valeurs_propres, P = np.linalg.eig(M)
D = np.diag(valeurs_propres)  # Matrice diagonale

print("Matrice M :\n", M)
print("\nMatrice diagonale D :\n", D)





### Exercice 8 - (Bonus) Se servir de la diagonalisation de M pour expliquer les tracés obtenus en 3 et 5.
print("TQT")
