# -*- coding: utf-8 -*-
"""TP 4 : Eléments finis d'une matrice"""

import numpy as np
import matplotlib.pyplot as plt


class Reponse:

    def __init__(self):
        pass


    def Q1_1(self):
        # Conditions initiales
        C0, R0 = 13, 10
        n_annees = 50

        # Initialisation des listes
        C = [C0]
        R = [R0]

        # Calcul des populations sur 50 ans
        for k in range(1, n_annees + 1):
            Ck = 0.5 * C[k - 1] + 0.4 * R[k - 1]
            Rk = -0.104 * C[k - 1] + 1.1 * R[k - 1]
            C.append(Ck)
            R.append(Rk)

        # Tracé
        plt.figure(1, figsize=(10, 6))
        plt.plot(range(n_annees + 1), C, label="Chouettes (Ck)", color="blue")
        plt.plot(range(n_annees + 1), R, label="Rats (Rk)", color="green")

        plt.title("Évolution des populations de chouettes et de rats")
        plt.xlabel("Année (k)")
        plt.ylabel("Population (milliers)")
        plt.grid()

        plt.legend()
        plt.show()


    def Q1_2(self):
        # Conditions initiales
        C0, R0 = 13, 10
        n_annees = 50

        # Initialisation des listes
        C = [C0]
        R = [R0]

        # Calcul des populations sur 50 ans
        for k in range(1, n_annees + 1):
            Ck = 0.5 * C[k - 1] + 0.4 * R[k - 1]
            Rk = -0.104 * C[k - 1] + 1.1 * R[k - 1]
            C.append(Ck)
            R.append(Rk)

        # Sélection des dernières 20 années (régime stabilisé)
        taille_echantillon = 20
        C_fin = C[-taille_echantillon:]
        R_fin = R[-taille_echantillon:]

        # Régression linéaire (Rk = a * Ck + b)
        A = np.vstack([C_fin, np.ones(len(C_fin))]).T
        a, b = np.linalg.lstsq(A, R_fin, rcond=None)[0]

        print(f"Ratio rats/chouettes à l'équilibre : {a}")


    def Q1_3(self):
        # Conditions initiales
        C0, R0 = 13, 10
        n_annees = 50

        # Initialisation des listes
        C = [C0]
        R = [R0]

        # Calcul des populations sur 50 ans
        for k in range(1, n_annees + 1):
            Ck = 0.5 * C[k - 1] + 0.4 * R[k - 1]
            Rk = -0.104 * C[k - 1] + 1.1 * R[k - 1]
            C.append(Ck)
            R.append(Rk)

        # Données (exemple avec les 20 dernières années)
        R = np.array(R[-20:])  # Remplacer par vos données

        # Variables pour la régression
        x = np.log(R[:-1])  # ln(R_{k-1})
        y = np.log(R[1:])  # ln(R_k)

        # Régression linéaire
        A = np.vstack([x, np.ones(len(x))]).T
        alpha, beta = np.linalg.lstsq(A, y, rcond=None)[0]

        t_rat = np.exp(alpha) - 1  # Conversion de α en taux t
        print(f"Taux de croissance mensuel des rats (t) : {t_rat:.6f}")


    def Q1_4(self):
        # Conditions initiales
        C0, R0 = 13, 10
        n_annees = 50

        # Initialisation des listes
        C = [C0]
        R = [R0]

        # Calcul des populations sur 50 ans
        for k in range(1, n_annees + 1):
            Ck = 0.5 * C[k - 1] + 0.4 * R[k - 1]
            Rk = -0.104 * C[k - 1] + 1.1 * R[k - 1]
            C.append(Ck)
            R.append(Rk)

        # Données temporelles et populations
        k = np.arange(len(R))  # Remplacer R par vos données
        ln_R = np.log(R)

        # Régression linéaire
        A = np.vstack([k, np.ones(len(k))]).T
        a, b = np.linalg.lstsq(A, ln_R, rcond=None)[0]

        t_rat = np.exp(a) - 1  # Conversion du coefficient en taux
        R0_estime = np.exp(b)  # Estimation de R0

        print(f"Taux de croissance mensuel des rats (t) : {t_rat:.6f}")
        print(f"Estimation de R0 : {R0_estime:.2f}")


    def Q1_5(self):
        # Conditions initiales
        C0, R0 = 13, 10
        n_annees = 50

        # Initialisation des listes
        C = [C0]
        R = [R0]

        # Fonction pour simuler le système
        def simulate(C0, R0, n_annees=50):
            C, R = [C0], [R0]
            for k in range(1, n_annees + 1):
                Ck = 0.5 * C[k - 1] + 0.4 * R[k - 1]
                Rk = -0.104 * C[k - 1] + 1.1 * R[k - 1]
                C.append(Ck)
                R.append(Rk)
            return C, R

        # Configurations initiales (C0, R0)
        configs = [(13, 10), (5, 15), (20, 5), (8, 12)]

        # Création des subplots
        plt.figure(2, figsize=(15, 10))
        for i, (C0, R0) in enumerate(configs, 1):
            C, R = simulate(C0, R0)

            # Subplot 1 : Évolution temporelle
            plt.subplot(2, 2, i)
            plt.plot(C, label=f"Chouettes (C0={C0})", color="blue")
            plt.plot(R, label=f"Rats (R0={R0})", color="green")
            plt.xlabel("Année (k)")
            plt.ylabel("Population")
            plt.title(f"Config C0={C0}, R0={R0}")
            plt.legend()
            plt.grid()

        plt.tight_layout()
        plt.show()


    def Q2_1(self):
        def algorithme_puissance(A, max_iter=100, tol=1e-6):
            """
            A : matrice carrée (numpy.ndarray)
            max_iter : nombre maximal d'itérations
            tol : tolérance pour la convergence
            Retourne (valeur_propre, vecteur_propre)
            """
            n = A.shape[0]
            v = np.random.rand(n)  # Vecteur initial aléatoire
            v = v / np.linalg.norm(v)  # Normalisation

            for _ in range(max_iter):
                Av = A @ v  # Produit matrice-vecteur
                v_new = Av / np.linalg.norm(Av)  # Normalisation
                lambda_est = v_new.T @ A @ v_new  # Estimation de la valeur propre (Rayleigh)

                if np.linalg.norm(v_new - v) < tol:  # Critère de convergence
                    break
                v = v_new

            return lambda_est, v_new


    def Q2_2(self):
        def algorithme_puissance(A, max_iter=100, tol=1e-6):
            """
            A : matrice carrée (numpy.ndarray)
            max_iter : nombre maximal d'itérations
            tol : tolérance pour la convergence
            Retourne (valeur_propre, vecteur_propre)
            """
            n = A.shape[0]
            v = np.random.rand(n)  # Vecteur initial aléatoire
            v = v / np.linalg.norm(v)  # Normalisation

            for _ in range(max_iter):
                Av = A @ v  # Produit matrice-vecteur
                v_new = Av / np.linalg.norm(Av)  # Normalisation
                lambda_est = v_new.T @ A @ v_new  # Estimation de la valeur propre (Rayleigh)

                if np.linalg.norm(v_new - v) < tol:  # Critère de convergence
                    break
                v = v_new

            return lambda_est, v_new

        # Définition de la matrice A
        A = np.array([[4, -1, 6],
                      [2, 1, 6],
                      [2, -1, 8]])

        # Application de l'algorithme de la puissance
        lambda_est, v_est = algorithme_puissance(A, max_iter=100, tol=1e-8)

        # Affichage des résultats
        print("Valeur propre dominante estimée :", lambda_est)
        print("Vecteur propre associé estimé :", v_est)


    def Q2_3(self):
        def algorithme_puissance_avec_erreur(A, max_iter=100, tol=1e-8):
            n = A.shape[0]
            v = np.random.rand(n)
            v = v / np.linalg.norm(v)
            erreurs = []

            for k in range(max_iter):
                Av = A @ v
                v_new = Av / np.linalg.norm(Av)
                lambda_est = v_new.T @ A @ v_new  # Quotient de Rayleigh
                erreur = abs(lambda_est - 9)  # Erreur |λ⁽ᵏ⁾ - 9|
                erreurs.append(erreur)

                if np.linalg.norm(v_new - v) < tol:
                    break
                v = v_new

            return lambda_est, v_new, np.array(erreurs)

        # Matrice donnée
        A = np.array([[4, -1, 6],
                      [2, 1, 6],
                      [2, -1, 8]])

        # Exécution
        lambda_est, v_est, erreurs = algorithme_puissance_avec_erreur(A)

        # Tracé de l'erreur
        plt.figure(3, figsize=(10, 5))
        plt.semilogy(erreurs, 'bo-', label="Erreur $E_k = |\lambda^{(k)} - 9|$")

        plt.title("Convergence de l'algorithme de la puissance")
        plt.xlabel("Itération $k$")
        plt.ylabel("Erreur $E_k$ (échelle log)")
        plt.grid(True, which="both", ls="--")

        plt.legend()
        plt.show()


    def Q2_4(self):
        def algorithme_puissance_avec_erreur(A, max_iter=100, tol=1e-8):
            n = A.shape[0]
            v = np.random.rand(n)
            v = v / np.linalg.norm(v)
            erreurs = []

            for k in range(max_iter):
                Av = A @ v
                v_new = Av / np.linalg.norm(Av)
                lambda_est = v_new.T @ A @ v_new  # Quotient de Rayleigh
                erreur = abs(lambda_est - 9)  # Erreur |λ⁽ᵏ⁾ - 9|
                erreurs.append(erreur)

                if np.linalg.norm(v_new - v) < tol:
                    break
                v = v_new

            return lambda_est, v_new, np.array(erreurs)

        # Matrice donnée
        A = np.array([[4, -1, 6],
                      [2, 1, 6],
                      [2, -1, 8]])

        # Exécution
        lambda_est, v_est, erreurs = algorithme_puissance_avec_erreur(A)

        # Données des erreurs (récupérées depuis 2.3)
        k = np.arange(len(erreurs))  # Itérations k=0,1,2,...
        y = np.log(erreurs)  # Transformation logarithmique

        # Régression linéaire
        A = np.vstack([k, np.ones(len(k))]).T
        a, b = np.linalg.lstsq(A, y, rcond=None)[0]
        t = np.exp(a)  # Taux de convergence t = e^a

        # Affichage des résultats
        print(f"Taux de convergence estimé (t) : {t:.6f}")
        print(f"Erreur modèle : ln(E_k) ≈ {a:.3f} * k + {b:.3f}")

        # Tracé
        plt.figure(4, figsize=(10, 5))

        plt.plot(k, y, 'bo', label="Données $\\ln(E_k)$")
        plt.plot(k, a * k + b, 'r-', label=f"Régression : $y = {a:.3f}k + {b:.3f}$")

        plt.title("Preuve de convergence linéaire ($\\ln(E_k) \\sim a \\cdot k + b$)")
        plt.xlabel("Itération $k$")
        plt.ylabel("$\\ln(E_k)$")
        plt.grid(True)

        plt.legend()
        plt.show()


    def Q2_5(self):
        def algorithme_puissance_avec_erreur(A, max_iter=100, tol=1e-8):
            n = A.shape[0]
            v = np.random.rand(n)
            v = v / np.linalg.norm(v)
            erreurs = []

            for k in range(max_iter):
                Av = A @ v
                v_new = Av / np.linalg.norm(Av)
                lambda_est = v_new.T @ A @ v_new  # Quotient de Rayleigh
                erreur = abs(lambda_est - 9)  # Erreur |λ⁽ᵏ⁾ - 9|
                erreurs.append(erreur)

                if np.linalg.norm(v_new - v) < tol:
                    break
                v = v_new

            return lambda_est, v_new, np.array(erreurs)

        # Matrice donnée
        A = np.array([[4, -1, 6],
                      [2, 1, 6],
                      [2, -1, 8]])

        # Exécution
        lambda_est, v_est, erreurs = algorithme_puissance_avec_erreur(A)

        # Données des erreurs (depuis 2.3)
        k = np.arange(len(erreurs))
        E_k = erreurs

        # Modèle théorique : E_k = C * (2/9)^k
        C = E_k[0] / (2 / 9) ** 0  # C = E_0
        modele_theorique = C * (2 / 9) ** k

        # Tracé
        plt.figure(5, figsize=(10, 5))
        plt.semilogy(k, E_k, 'bo', label="Erreur observée $E_k$")
        plt.semilogy(k, modele_theorique, 'r--', label=f"Modèle théorique $C \\cdot (2/9)^k$")

        plt.title("Validation du taux théorique $t = 2/9$")
        plt.xlabel("Itération $k$")
        plt.ylabel("Erreur $E_k$ (échelle log)")
        plt.grid(True)

        plt.legend()
        plt.show()





if __name__ == "__main__":
    reponse = Reponse()

    # Exercice 1 – Un système proie/prédateur
    # 1.1) Modéliser le système rats/chouettes : tracer le nombre de
    # chouettes et de rats en fonction du temps en considérant qu’il y a
    # C0 = 13 chouettes et R0 = 10 (milliers de) rats au départ.
    reponse.Q1_1()

    # 1.2) Comment calculer le ratio rats/chouettes vers lequel
    # le système converge en utilisant une régression linéaire ? Le calculer.
    reponse.Q1_2()

    # 1.3) La population de rats semble croître à un taux fixe t par mois.
    # Si cette intuition est juste, que vaut Rk en fonction de Rk−1 ?
    # En déduire une estimation de t par régression linéaire.
    # Même question pour les chouettes.
    reponse.Q1_3()

    # 1.4) Essayons de confirmer le taux de croissance d'une autre manière.
    # Si l’intuition est juste, que vaut Rk en fonction de k ?
    # En déduire une estimation de t par régression linéaire.
    # Même question pour les chouettes.
    reponse.Q1_4()

    # 1.5) Utiliser la fonction plt.subplot() pour tracer dans la même figure plusieurs graphes.
    # Afficher les courbes pour différentes configurations (C0, R0) de départ.
    # Reprendre les questions précédentes pour calculer le ratio et les taux dans
    # chaque configuration. Quel est l’effet sur la précision des estimations ?
    # Comment améliorer cette précision ?
    reponse.Q1_5()





    # Exercice 2 – L’algorithme de la puissance
    # 2.1) Implémenter l’algorithme ALGO 9.1 qui permet d'obtenir une approximation
    # de la plus grande valeur propre d'une matrice ainsi qu’un vecteur propre associé.
    reponse.Q2_1()

    #                                            4 −1 6
    # 2.2) Appliquer cet algorithme à la matrice 2  1 6. Nous avons vu en cours que la
    #                                            2 −1 8                                    1
    # plus grande valeur propre de cette matrice est 9 et qu’un vecteur propre associé est 1.
    #                                                                                      1
    reponse.Q2_2()

    # 2.3) Calculer l’erreur Ek pour chaque itération k entre la valeur
    # approchée de la plus grande valeur propre et la valeur exacte (qui vaut 9).
    reponse.Q2_3()

    # 2.4) Montrer au moyen d'une régression linéaire et d'un changement de
    # variables logarithmique que l’algorithme itératif de la puissance converge
    # linéairement, c’est-à-dire qu’il existe une taux t tel que Ek = O(t^k).
    reponse.Q2_4()

    # 2.5) Montrer que le taux t vaut t = | \frac{λmin}{λmax} | avec λ_{min} et λ_{max}
    # la plus petite et la plus grande valeur propres théoriques (ici, 2 et 9).
    reponse.Q2_5()
