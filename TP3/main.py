# -*- coding: utf-8 -*-
"""TP 3 : Calcul approché d'une intégrale et d'un gradient"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress


class Reponse:

    def __init__(self):
        pass


    def Q1_1(self):
        def f(x):
            return x * np.sin(x)

        def rectangle_gauche(a, b, n):
            h = (b - a) / n
            integrale = 0.0
            for i in range(n):
                xi = a + i * h  # Point gauche du sous-intervalle
                integrale += f(xi) * h
            return integrale

        # Calcul avec n = 20
        a, b = 0, np.pi / 2
        n = 20
        approx = rectangle_gauche(a, b, n)
        print("Approximation de I :", approx)


    def Q1_2(self):
        def f(x):
            return x * np.sin(x)

        def trapezes(a, b, n):
            h = (b - a) / n
            integrale = (f(a) + f(b)) / 2  # Termes aux extrémités
            for i in range(1, n):
                xi = a + i * h
                integrale += f(xi)
            integrale *= h
            return integrale

        # Calcul avec n = 20
        a, b = 0, np.pi / 2
        n = 20
        approx = trapezes(a, b, n)
        print("Approximation de I :", approx)


    def Q1_3(self):
        # - Valeur exacte : \(I = 1 \)
        # - Rectangles à gauche : 0.9388291729713408 => Erreur: ~0.37 % (sous-estime)
        # - Trapèzes : 1.0005142004781495 => Erreur: ~0.002 % (sur-estime légèrement)

        # - Conclusion :
        # La méthode des trapèzes est plus précise que les rectangles pour un même `n`, car elle 
        # corrige partiellement l'erreur en approximant par des segments linéaires (au lieu de constantes).

        # - Visualisation :
        #     - Rectangles: Erreur en \(O(h) \) → Convergence lente.
        #     - Trapèzes: Erreur en \(O(h ^ 2) \) → Convergence rapide.
        pass


    def Q1_4(self):
        def f(x):
            return x * np.sin(x)

        def rectangle_gauche(a, b, n):
            h = (b - a) / n
            integrale = 0.0
            for i in range(n):
                xi = a + i * h
                integrale += f(xi) * h
            return integrale

        # Valeur exacte
        I_exact = 1.0

        # Différentes valeurs de n
        n_values = [20, 50, 100, 150, 1000]

        plt.figure(1)

        for n in n_values:
            approx = rectangle_gauche(0, np.pi / 2, n)

            # Tracé de l'erreur en fonction de 1/n
            plt.plot(1/n, abs(approx - I_exact), marker="x", label=f"n = {n}")

        plt.title("Erreur de la méthode des rectangles à gauche")
        plt.xlabel("1 / n")
        plt.ylabel("Erreur")

        plt.grid(True)

        plt.legend()
        plt.show()


    def Q1_5(self):
        def f(x):
            return x * np.sin(x)

        def rectangle_gauche(a, b, n):
            h = (b - a) / n
            return sum(f(a + i * h) * h for i in range(n))

        def trapezes(a, b, n):
            h = (b - a) / n
            return (h / 2) * (f(a) + f(b) + 2 * sum(f(a + i * h) for i in range(1, n)))

        I_exact = 1.0
        n_values = [20, 50, 100, 150, 1000]

        # Calcul des erreurs
        err_rect = [abs(rectangle_gauche(0, np.pi / 2, n) - I_exact) for n in n_values]
        err_trap = [abs(trapezes(0, np.pi / 2, n) - I_exact) for n in n_values]
        inv_n = [1 / n for n in n_values]

        # Tracé
        plt.figure(2)

        plt.plot(inv_n, err_rect, 'o', label="Rectangles)")
        plt.plot(inv_n, err_trap, 's', label="Trapèzes")

        plt.title("Convergence des méthodes d'intégration")
        plt.xlabel("1 / n")
        plt.ylabel("Erreur absolue")
        plt.grid(True)

        plt.legend()
        plt.show()


    def Q1_6(self):
        def f(x):
            return x * np.sin(x)

        def rectangle_gauche(a, b, n):
            h = (b - a) / n
            return sum(f(a + i * h) * h for i in range(n))

        def trapezes(a, b, n):
            h = (b - a) / n
            return (h / 2) * (f(a) + f(b) + 2 * sum(f(a + i * h) for i in range(1, n)))

        n_values = [20, 50, 100, 150, 1000]

        # Calcul des erreurs
        log_n = np.log(n_values)
        log_err_rect = np.log(np.array([abs(rectangle_gauche(0, np.pi / 2, n) - 1.0) for n in n_values]))
        log_err_trap = np.log(np.array([abs(trapezes(0, np.pi / 2, n) - 1.0) for n in n_values]))

        def estimate_p(log_n, log_err):
            # Calcul des termes pour la pente (p = -pente)
            n_points = len(log_n)
            S_xy = np.sum(log_n * log_err) - (np.sum(log_n) * np.sum(log_err)) / n_points
            S_xx = np.sum(log_n ** 2) - (np.sum(log_n)) ** 2 / n_points
            p = -S_xy / S_xx  # pente = -p
            return p

        p_rect = estimate_p(log_n, log_err_rect)
        p_trap = estimate_p(log_n, log_err_trap)

        print(f"Ordre de convergence (Rectangles): p = {p_rect:.3f}")
        print(f"Ordre de convergence (Trapèzes): p = {p_trap:.3f}")


    def Q1_7(self):
        # - Rectangles à gauche: Ordre 1
        #     Erreur 1/n => Convergence lente.
        #     Exemple : Pour n=1000, erreur = 10^(-4).
        
        # - Trapèzes : Ordre 2
        #     Erreur 1/n^(2) → Convergence rapide.
        #     Exemple : Pour n=1000, erreur = 10^(-7).

        # Conclusion : Les trapèzes sont plus précis à `n` égal.
        pass


    def Q2_1(self):
        def F(x, y):
            return 1 - 1 / (1 + 0.5 * x ** 2 + y ** 2)


    def Q2_2(self):
        # Définition de la fonction F
        def F(x, y):
            return 1 - 1 / (1 + 0.5 * x ** 2 + y ** 2)

        # Création de la grille
        x = np.linspace(-5, 5, 100)
        y = np.linspace(-5, 5, 100)
        X, Y = np.meshgrid(x, y)

        # Calcul des valeurs de F sur la grille
        Z = F(X, Y)

        # Tracé des lignes de niveau
        plt.figure(3, figsize=(8, 6))
        contour = plt.contour(X, Y, Z, 12, colors='black')  # 12 lignes de niveau
        plt.clabel(contour, inline=True, fontsize=8)  # Ajout des valeurs sur les lignes
        plt.title('Lignes de niveau de F(x, y)')

        plt.xlabel('x')
        plt.ylabel('y')
        plt.colorbar()  # Ajout d'une barre de couleur
        plt.grid(True)

        plt.show()


    def Q2_3(self):
        def F(x, y):
            return 1 - 1 / (1 + 0.5 * x ** 2 + y ** 2)

        def dFdx_right(X, Y, h=1e-5):
            """Approximation de ∂F/∂x par différences finies décentrées à droite."""
            return (F(X + h, Y) - F(X, Y)) / h

        # Discrétisation de l'espace
        x = np.linspace(-5, 5, 100)
        y = np.linspace(-5, 5, 100)
        X, Y = np.meshgrid(x, y)

        # Calcul de ∂F/∂x sur la grille
        dFdx = dFdx_right(X, Y)

        # Visualisation
        plt.figure(4, figsize=(10, 6))
        plt.contourf(X, Y, dFdx, 20, cmap='coolwarm')
        plt.colorbar(label='∂F/∂x')

        plt.title('Approximation de ∂F/∂x par différences finies décentrées à droite')
        plt.xlabel('x')
        plt.ylabel('y')

        plt.show()


    def Q2_4(self):
        def F(x, y):
            return 1 - 1 / (1 + 0.5 * x ** 2 + y ** 2)

        def dFdy_right(X, Y, h=1e-5):
            """Approximation de ∂F/∂y par différences finies décentrées à droite"""
            return (F(X, Y + h) - F(X, Y)) / h

        # Création de la grille
        x = np.linspace(-5, 5, 100)
        y = np.linspace(-5, 5, 100)
        X, Y = np.meshgrid(x, y)

        # Calcul de ∂F/∂y
        dFdy = dFdy_right(X, Y)

        # Visualisation
        plt.figure(5, figsize=(10, 6))
        plt.contourf(X, Y, dFdy, 20, cmap='coolwarm')
        plt.colorbar(label='∂F/∂y')

        plt.title('Approximation de ∂F/∂y par différences finies décentrées à droite')
        plt.xlabel('x')
        plt.ylabel('y')

        plt.show()


    def Q2_5(self):
        import numpy as np
        import matplotlib.pyplot as plt

        def F(x, y):
            return 1 - 1 / (1 + 0.5 * x ** 2 + y ** 2)

        def gradient_F(X, Y, h=1e-5):
            """Calcule le gradient approximatif (dFdx, dFdy) en chaque point"""
            dFdx = (F(X + h, Y) - F(X - h, Y)) / (2 * h)  # Différence centrée
            dFdy = (F(X, Y + h) - F(X, Y - h)) / (2 * h)  # Différence centrée
            return dFdx, dFdy

        # Création de la grille (moins dense pour une meilleure visibilité)
        x = np.linspace(-5, 5, 15)  # 15 points au lieu de 100 pour éviter la surcharge
        y = np.linspace(-5, 5, 15)
        X, Y = np.meshgrid(x, y)

        # Calcul du gradient
        dFdx, dFdy = gradient_F(X, Y)

        # Tracé
        plt.figure(6, figsize=(10, 8))

        # 1. Lignes de niveau
        Z = F(X, Y)
        contour = plt.contour(X, Y, Z, 12, colors='black', alpha=0.5)
        plt.clabel(contour, inline=True, fontsize=8)

        # 2. Vecteurs gradient
        plt.quiver(X, Y, dFdx, dFdy, color='red', scale=40, width=0.002)

        plt.title('Gradient de $F(x,y)$ et lignes de niveau')
        plt.xlabel('x')
        plt.ylabel('y')
        plt.grid(True)

        plt.show()


    def Q2_6(self):
        # 1. Le gradient (approché ou exact) indique bien la direction de plus forte augmentation de F.
        # 2. -𝛁F donne la direction de descente la plus raide, utile pour minimiser F.
        # 3. Visualisation confirmée:
        #     - Vecteurs ⟂ aux lignes de niveau.
        #     - Plus longs où F varie vite(ex: près de l’origine).
        # Utilité: Base des méthodes d’optimisation comme la descente de gradient.
        pass





if __name__ == "__main__":
    reponse = Reponse()

    # # Exercice 1 – Convergence de l'approximation d'une intégrale
    # 1.1) Implémenter la méthode des rectangles à gauche et déterminer une
    # approximation de I en prenant n = 20 sous-intervalles dans[0, pi/2].
    reponse.Q1_1()

    # 1.2) Implémenter la méthode des trapèzes et déterminer une valeur
    # approchée de I en prenant n = 20 sous-intervalles dans[0, pi/2].
    reponse.Q1_2()

    # 1.3) Comparer les deux valeurs obtenues à la valeur exacte. Que pouvez-vous dire ?
    reponse.Q1_3()

    # 1.4) En augmentant le nombre de sous-intervalles n (par exemple n in
    # # {20, 50, 100, 150, 1000}), tracer l'erreur obtenue par la formule
    # des rectangles à gauche en fonction de 1/n.
    reponse.Q1_4()

    # # 1.5) Sur la même figure tracer l'erreur obtenue par la formule des
    # trapèzes en fonction de 1 n.
    reponse.Q1_5()

    # 1.6) Effectuer un changement de variables logarithmiques pour déterminer
    # # l'ordre de convergence des deux méthodes au moyen d'une régression.
    reponse.Q1_6()

    # # 1.7) Quel est l'ordre de la méthode des rectangles à gauche
    # et celui de la méthode des trapèzes ?
    reponse.Q1_7()





    # Exercice 2 – Gradient et direction de plus forte descente
    # Soit F: [-5, 5] * [-5, 5] → R la fonction définie par F(x, y) = 1- 1 1 + 0.5 x2 + y2.
    # Le but de l'exercice est d'utiliser une approximation du gradient pour 
    # visualiser que le gradient correspond à la direction de plus forte descente.

    # 2.1) Implémenter la fonction F en python.
    reponse.Q2_1()

    # 2.2) Visualiser sur une figure les lignes de niveau de F. Il s'agit
    # des lignes de R^2 sur lesquelles la fonction F est constante. Pour cela,
    # il faudra discrétiser l'espace [-5, 5] * [-5, 5] en une grille au moyen
    # de la fonction python np.meshgrid.Les lignes de niveaux sont tracées par
    # la commande python plt.contour(X, Y, F(X, Y), 12)(ici, 12 lignes de niveau sont tracées).
    reponse.Q2_2()

    # 2.3) Implémenter une fonction qui calcule une approximation de la dérivée
    # partielle ∂/(∂x) F en tous les points de la grille au moyen de la formule
    # des différences finies décentrée à droite.
    reponse.Q2_3()

    # 2.4) Faire de même pour la dérivée partielle ∂/(∂y) F.
    reponse.Q2_4()

    # 2.5) Sur la figure précédente, tracer en tout point de la grille le gradient
    # approché de la fonction F. Pour tracer des vecteurs de coordonnées(a, b)
    # en tout point(X, Y) d'une grille, il faut utiliser la commande python plt.quiver(X, Y, a, b).
    reponse.Q2_5()

    # 2.6) Conclure.
    reponse.Q2_6()
