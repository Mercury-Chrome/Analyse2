# -*- coding: utf-8 -*-
"""TP 2 : Approximation polynomiale et changements de base"""

import numpy as np
import matplotlib.pyplot as plt


class Reponse:

    def __init__(self):
        pass


    def Q1_1(self):
        # 1. Définition du polynôme sous 3 formes différentes (pour pédagogie)
        def polynome_horner(x):
            """Évaluation optimisée par la méthode d'Horner (moins d'opérations arithmétiques)"""
            return ((x + 2) * x**2) + 3 # Forme factorisée : x³ + 2x² + 3 = (x + 2)x² + 3
        
        # 1. Création de l'échantillonnage
        x = np.linspace(-3, 2, 400)
        y = polynome_horner(x)
        
        # 2. Configuration du graphique
        plt.figure(1)
        plt.plot(x, y, label=r"$P(x) = x^3 + 2x^2 + 3$", color='blue', linewidth=2)
        
        # 3. Personnalisation avancée
        plt.title("Courbe du polynôme cubique")
        plt.xlabel("x")
        plt.ylabel("P(x)")
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.axhline(0, color='black', linewidth=0.5)
        plt.axvline(0, color='black', linewidth=0.5)

        # 4. Affichage
        plt.legend()
        plt.show()


    def Q1_2(self):
        # Chargement des données depuis "polynome.txt"
        data = np.loadtxt("polynome.txt")  # Charge en une matrice (N, 2)

        x = data[:, 0]  # Colonne 1 : longueurs
        y = data[:, 1]   # Colonne 2 : largeurs
        
        # Tracé des points
        plt.figure(2)
        plt.plot(x, y, 'o', markersize=5, label=r'Largeur = $f(Longueur)$')

        plt.title(r'Les fonctions', fontsize=14, fontweight='bold')
        plt.xlabel('x')
        plt.ylabel('y')
        plt.grid(True)

        # Affichage
        plt.legend()
        plt.show()


    def Q1_3(self):
        # 1. Chargement des données (supposées être des paires x-y)
        data = np.loadtxt("polynome.txt")
        x, y = data[:, 0], data[:, 1]

        # 2. Filtrage des valeurs positives (log non défini sinon)
        mask = x > 0
        x_log, y_log = np.log(x[mask]), np.log(y[mask])

        # 3. Régression linéaire en log-log
        a, b = np.polyfit(x_log, y_log, 1)
        degre_estime = a  # La pente donne le degré estimé

        # 4. Tracé log-log avec la droite de régression
        plt.figure(3)
        plt.scatter(x_log, y_log, color='red', label="Données (log-log)")
        plt.plot(x_log, a * x_log + b, 'b--', label=f"Régression (degré estimé = {degre_estime:.2f})")

        plt.title("Estimation du degré polynomial par transformation log-log")
        plt.xlabel("log(x)")
        plt.ylabel("log(y)")
        plt.grid(True)

        plt.legend()
        plt.show()

        print(f"Degré polynomial estimé : {degre_estime:.2f}")
    

    def Q1_4(self):
        # 1. Chargement des données
        data = np.loadtxt("polynome.txt")
        x, y = data[:, 0], data[:, 1]
        
        ### Affiche les régression linéaires
        # t = np.linspace(-2, 3, 100)
        # for i in range(2, 4 + 1):
        #     f = np.poly1d(list(np.polyfit(x, y, deg=i)))
        #     plt.plot(t, f(t), '-', label=f'Régressions de degré {i}')

        # # 3. Personnalisation avancée
        # plt.title("Les régressions ainsi que les données brutes", fontsize=14, pad=15)
        # plt.xlabel('x', fontsize=12)  # Unité ajoutée
        # plt.ylabel('y', fontsize=12)
        # plt.grid(True, linestyle='--', alpha=0.4)

        # # Affichage
        # plt.legend()
        # plt.show()

        for i in [2, 3, 4]:
            # Prédictions du modèle
            P = np.poly1d( list(np.polyfit(x, y, deg=i)) )
            largeurs_predites = P(x)

            # Calcul des résidus
            residus = np.abs(y - largeurs_predites)

            somme = np.sum(residus * residus)

            print(f"Degré {i}, Le résidus : {somme}\n")


    def Q2_1(self):
        # 1. Chargement des données depuis le fichier (ex: "kangourous.txt")
        data = np.loadtxt("kangourous.txt")  # Supposé être de forme (n, 2)

        # 2. Transformation en matrice (2, n)
        Kc = data.T  # Transposée pour passer de (n, 2) à (2, n)

        # Vérification
        print("Shape de Kc:", Kc.shape)  # Doit afficher (2, n)
        print("Matrice Kc:\n", Kc)


    def Q2_2(self):
        # 1. Chargement des données (supposées dans Kc, forme (2, n))
        Kc = np.loadtxt("kangourous.txt").T  # Déjà fait en 2.1

        # 2. Régression linéaire (y = a*x + b)
        x_data, y_data = Kc[0], Kc[1]  # Récupération des abscisses/ordonnées
        a, b = np.polyfit(x_data, y_data, 1)  # Calcul des coefficients

        # 3. Création de Rc (évaluation de la droite sur [0, 900])
        x_Rc = np.linspace(0, 900, 901)
        y_Rc = a * x_Rc + b # y = a*x + b

        # 4. Tracé
        plt.figure(4)
        plt.scatter(x_data, y_data, color='red', label='Données originales (Kc)', alpha=0.5)
        plt.plot(x_Rc, y_Rc, 'b-', label=f'Régression: y = {a:.2f}x + {b:.2f}')

        plt.title("Régression linéaire sur les données des Kangourous")
        plt.xlabel("x")
        plt.ylabel("y")
        plt.grid(True)

        plt.legend()
        plt.show()

        # Affichage des coefficients
        print(f"Coefficients de la droite : a = {a:.4f}, b = {b:.4f}")


    def Q2_3(self):
        Kc = np.loadtxt("kangourous.txt").T  # Données des Kangourous

        # 1. Centrer les données (soustraire la moyenne)
        Kc_centre = Kc - np.mean(Kc, axis=1, keepdims=True)

        # 2. Calcul de la matrice de covariance (formule (1/n) * X.X^T)
        n = Kc.shape[1]
        C = (1 / n) * (Kc_centre @ Kc_centre.T)  # Produit matriciel

        print(f"Matrice de covariance C:\n{C}")


    def Q2_4(self):
        Kc = np.loadtxt("kangourous.txt").T  # Données des Kangourous

        # 1. Centrer les données (soustraire la moyenne)
        Kc_centre = Kc - np.mean(Kc, axis=1, keepdims=True)

        # 2. Calcul de la matrice de covariance (formule (1/n) * X.X^T)
        n = Kc.shape[1]
        C = (1 / n) * (Kc_centre @ Kc_centre.T)  # Produit matriciel

        # 1. Calcul des valeurs/vecteurs propres
        valeurs_propres, P = np.linalg.eig(C)

        # 2. Construction de D (matrice diagonale)
        D = np.diag(valeurs_propres)

        # Vérification de la décomposition (C = P D P^-1)
        C_recomposee = P @ D @ np.linalg.inv(P)

        print(f"Matrice des vecteurs propres P:\n {P}")
        print(f"Valeurs porpres : {valeurs_propres}")
        print(f"Matrice diagonale D:\n{D}")
        print(f"Vérification C = P * D * P^(-1) (erreur): {np.linalg.norm(C - C_recomposee)}")


    def Q2_5(self):
        Kc = np.loadtxt("kangourous.txt").T  # Données des Kangourous

        # 1. Centrer les données (soustraire la moyenne)
        Kc_centre = Kc - np.mean(Kc, axis=1, keepdims=True)

        # 2. Calcul de la matrice de covariance (formule (1/n) * X.X^T)
        n = Kc.shape[1]
        C = (1 / n) * (Kc_centre @ Kc_centre.T)  # Produit matriciel

        # 3. Calcul des valeurs/vecteurs propres
        _, P = np.linalg.eig(C)

        # 4. Projection dans la base des vecteurs propres
        Kvp = np.linalg.inv(P) @ Kc  # Kvp = P^{-1} @ Kc

        # 5. Tracé des données originales et transformées
        plt.figure(figsize=(12, 6))

        # Sous-figure 1: Données originales (centrées)
        plt.subplot(1, 2, 1)
        plt.scatter(Kc[0], Kc[1], color='blue', alpha=0.5, label='Données originales (centrées)')

        plt.axhline(0, color='black', linestyle='--', linewidth=0.5)
        plt.axvline(0, color='black', linestyle='--', linewidth=0.5)

        plt.title("Données dans la base initiale")
        plt.xlabel("x")
        plt.ylabel("y")
        plt.grid(True)

        plt.legend()

        # Sous-figure 2: Données dans la base des vecteurs propres
        plt.subplot(1, 2, 2)
        plt.scatter(Kvp[0], Kvp[1], color='red', alpha=0.5, label='Données dans la base VP')

        plt.axhline(0, color='black', linestyle='--', linewidth=0.5)
        plt.axvline(0, color='black', linestyle='--', linewidth=0.5)

        plt.title("Données dans la base des vecteurs propres")
        plt.xlabel("Composante principale 1")
        plt.ylabel("Composante principale 2")
        plt.grid(True)

        plt.legend()

        plt.tight_layout()
        plt.show()


    def Q2_6(self):
        Kc = np.loadtxt("kangourous.txt").T  # Données des Kangourous

        # 1. Centrer les données (soustraire la moyenne)
        Kc_centre = Kc - np.mean(Kc, axis=1, keepdims=True)

        # 2. Calcul de la matrice de covariance (formule (1/n) * X.X^T)
        n = Kc.shape[1]
        C = (1 / n) * (Kc_centre @ Kc_centre.T)  # Produit matriciel

        # 3. Calcul des valeurs/vecteurs propres
        _, P = np.linalg.eig(C)

        # 4. Projection dans la base des vecteurs propres
        Kvp = np.linalg.inv(P) @ Kc  # Kvp = P^{-1} @ Kc

        # 1. Régression linéaire sur Kvp (y_vp = a * x_vp + b)
        x_vp, y_vp = Kvp[0], Kvp[1]
        a, b = np.polyfit(x_vp, y_vp, 1)  # Calcul des coefficients

        # 2. Création de la droite de régression
        x_reg = np.linspace(min(x_vp), max(x_vp), 100)
        y_reg = a * x_reg + b

        # 3. Tracé
        plt.figure(figsize=(10, 6))
        plt.scatter(x_vp, y_vp, color='red', alpha=0.5, label='Données dans la base VP')
        plt.plot(x_reg, y_reg, 'b-', linewidth=2, label=f'Régression: y = {a:.3f}x + {b:.3f}')

        plt.axhline(0, color='black', linestyle='--', linewidth=0.5)
        plt.axvline(0, color='black', linestyle='--', linewidth=0.5)

        plt.title("Régression linéaire dans la base des vecteurs propres")
        plt.xlabel("Composante principale 1")
        plt.ylabel("Composante principale 2")
        plt.grid(True)

        plt.legend()
        plt.show()

        # Affichage des coefficients
        print(f"Coefficients de la droite : a = {a}, b = {b}")

    def Q2_7(self):
        Kc = np.loadtxt("kangourous.txt").T  # Données des Kangourous

        # 1. Centrer les données (soustraire la moyenne)
        Kc_centre = Kc - np.mean(Kc, axis=1, keepdims=True)

        # 2. Calcul de la matrice de covariance (formule (1/n) * X.X^T)
        n = Kc.shape[1]
        C = (1 / n) * (Kc_centre @ Kc_centre.T)  # Produit matriciel

        # 3. Calcul des valeurs/vecteurs propres
        _, P = np.linalg.eig(C)

        # 4. Projection dans la base des vecteurs propres
        Kvp = np.linalg.inv(P) @ Kc  # Kvp = P^{-1} @ Kc

        # Données projetées Kvp (supposées définies)
        x_vp, y_vp = Kvp[0], Kvp[1]

        # Régression linéaire
        a, b = np.polyfit(x_vp, y_vp, 1)
        x_reg = np.linspace(500, 1000, 100)  # Intervalle x forcé
        y_reg = a * x_reg + b

        # Tracé
        plt.figure(figsize=(10, 2))
        plt.scatter(x_vp, y_vp, color='red', marker='x')
        plt.plot(x_reg, y_reg, 'b-')

        plt.xlim(500, 1000)  # Intervalle abscisses
        plt.ylim(-150, 150)  # Intervalle ordonnées

        plt.show()





if __name__ == '__main__':
    reponse = Reponse()

    # Exercice 1 – Régression polynomiale
    # 1.1) Ecrire le polynôme x3 + 2x2 + 3 en Python. Tracer sa courbe.
    reponse.Q1_1()

    # 1.2) Importer les données de "polynome.txt" dans une matrice. Tracer.
    reponse.Q1_2()

    # 1.3) Effectuer un changement de variables en log pour obtenir une évaluation
    # grossière du degré du polynôme qui permettrait de modéliser ces données.
    reponse.Q1_3()

    # 1.4) Effectuer une régression polynomiale de degré 2, 3 et 4.
    # Calculer les résidus pour chaque polynôme.
    reponse.Q1_4()





    # Exercice 2 – Changement de base
    # 2.1) Reprendre les données des Kangourous, importer les
    # données dans une matrice Kc. On prendra soin d’écrire Kc
    # sous forme de matrice à deux lignes, n colonnes.
    reponse.Q2_1()

    # 2.2) Comme lors du TP1, effectuer une régression linéaire sur
    # les données. Evaluer la droite sur x=np.linspace(0,900,901), noter
    # cet échantillon Rc. Tracer la droite et les données sur la même figure.
    reponse.Q2_2()
    
    # 2.3) Calculer la matrice C de covariance associée aux données.
    reponse.Q2_3()
    
    # 2.4) Calculer les valeurs propres et vecteurs propres de la
    # matrice C à l’aide des fonctions np.linalg.eig et np.diag().
    # Nommer P et D les matrices dans la décomposition C = P DP −1.
    reponse.Q2_4()

    # 2.5) Calculer Kvp, les données dans la base des vecteurs propres
    # et les tracer.
    reponse.Q2_5()

    # 2.6) Effectuer une régression linéaire sur les données dans cette
    # base, et tracer la droite.
    reponse.Q2_6()

    # 2.7) Gérer l’affichage de fac¸on à obtenir la figure suivante :
    reponse.Q2_7()
