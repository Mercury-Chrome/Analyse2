# -*- coding: utf-8 -*-
"""TP1 : Approximations linéaires sur des données"""
import numpy as np
import matplotlib.pyplot as plt



class Reponse:
    def __init__(self):
        pass


    def Q1_2(self):
        # 1. Création de l'échantillonnage
        x = np.linspace(0, 10, 11)  # De 0 à 10 inclus avec pas d'un
        y = np.sqrt(x)              # Calcul racine carrée

        # 2. Configuration du graphique
        plt.figure(1)
        plt.plot(x, y, label=r'$f(x) = \sqrt{x}$')

        # 3. Personnalisation avancée
        plt.title(r'Fonction racine carrée', fontsize=14, pad=15)
        plt.xlabel('x')
        plt.ylabel('y')
        plt.grid(True)

        # 4. Affichage
        plt.legend()
        plt.show()


    def Q1_3(self):
        plt.figure(2)

        # 1. Création
        plt.plot([1, 2, 3], [1, 4, 9], label=r"$x^2$")
        plt.title("Graphique A")
        plt.grid(True)

        # 2. Nettoyage + réutilisation
        plt.clf()   # Clear le graphique A
        plt.plot([1, 2, 3], [1, 2, 3], 'g-', label="x")
        plt.title("Graphique B")
        plt.grid(True)

        # 3. Affichage
        plt.legend()      # Affiche uniquement le dernier contenu (Graphique B)
        plt.show()


    def Q1_4(self):

        x = np.linspace(0, 5, 100)  # 100 points entre 0 - 5

        plt.figure(figsize=(10, 5))
        plt.plot(x, np.sqrt(x), 'b', label='Racine carrée')
        plt.plot(x, x**2, 'r', label='Carré')
        plt.grid(True)

        plt.title('Comparaison racine/carré')
        plt.xlabel('x')
        plt.ylabel('f(x)')

        # Affichage
        plt.legend()
        plt.show()


        # Figure 1 - Racine
        plt.figure(3)

        plt.plot(x, np.sqrt(x), 'g-', label=r'$f(x) = \sqrt{x}$')
        plt.title('Fonction racine carrée')
        plt.grid(True)

        # Figure 2 - Carré
        plt.figure(4)

        plt.plot(x, x**2, 'm-', label=r'$f(x) = x^2$')
        plt.title('Fonction carrée')
        plt.grid(True)

        # Affichage
        plt.legend()
        plt.show()


    def Q1_5(self):
        # plt.savefig('graphe.png')     # Fond blanc
        # Le faire après la construction d'un graphique
        pass


    def Q1_6(self):
        ### QUESTION 1.6
        def somme(operant1: float, operant2: float) -> float:
            return operant1 + operant2

        # Appel
        print (f"Somme de 3 et 5 : {somme(3, 5)}")


    def Q1_7(self):
        matrice_a = np.array(
            [[1, -1, 2],
            [4, -6, 12],
            [-1, -5, 12]], dtype=np.float32)
        
        print(f"Matrice 3x3 :\n{matrice_a}")


    def Q1_8(self):
        matrice_a = np.array(
            [[1, -1, 2],
             [4, -6, 12],
             [-1, -5, 12]], dtype=np.float32)

        print(f"Addition de matrix :\n{matrice_a + matrice_a}")
        print(f"Multiplication de matrix :\n{matrice_a @ matrice_a}")


    def Q1_9(self):
        matrice_a = np.array(
            [[1, -1, 2],
             [4, -6, 12],
             [-1, -5, 12]], dtype=np.float32)

        det = np.linalg.det(matrice_a)
        print(f"Déterminant : {det}")

        if det != 0:
            A_inv = np.linalg.inv(matrice_a)
            print(f"Matrice inverse :\n{np.round(A_inv, 4)}")  # Arrondi à 4 décimales


    def Q1_10(self):
        matrice_a = np.array(
            [[1, -1, 2],
             [4, -6, 12],
             [-1, -5, 12]], dtype=np.float32)

        # Extraction première ligne (indice 0)
        ligne1 = matrice_a[0, :]  # ou A[0]

        # Somme des éléments
        somme_ligne1 = np.sum(ligne1)  # ou ligne1.sum()

        print("Première ligne :", ligne1)
        print("Somme première ligne :", somme_ligne1)

        # Calculer le vecteur des sommes ligne par ligne
        sommes_lignes = [np.sum(ligne) for ligne in matrice_a]

        print("Sommes par ligne :", sommes_lignes)
    

    def Q1_11(self):
        matrice_a = np.array(
            [[1, -1, 2],
             [4, -6, 12],
             [-1, -5, 12]], dtype=np.float32)

        # Application du cosinus
        cos_A = np.cos(matrice_a)
        print(f"Cosinus de la matrice :\n{np.round(cos_A, 4)}")  # Arrondi à 4 décimales

        # Une meilleure visualisation
        plt.figure(5)
        x = np.linspace(-10, 15, 500)

        plt.plot(x, np.cos(x), label='cos(x)')
        plt.scatter(matrice_a.flatten(), cos_A.flatten(), color='red', label='Valeurs de A')

        plt.axhline(0, color='black', linewidth=0.5)

        plt.title("Comportement du cosinus sur les valeurs de la matrice")
        plt.xlabel('x')
        plt.ylabel('y')
        plt.grid()

        # Affichage
        plt.legend()
        plt.show()


    def Q2_1(self):
        # Chargement des données
        data : np.ndarray = np.loadtxt("kangourous.txt")

        # Vérification de la structure
        print(f"Shape de la matrice : {data.shape}")
        # Doit afficher (n, 2) pour n échantillons


    def Q2_2(self):
        # Chargement des données
        data : np.ndarray = np.loadtxt("kangourous.txt")

        # 1. Création de l'échantillonnage
        longueurs = data[:, 0]  # Colonne 1 : longueurs
        largeurs = data[:, 1]   # Colonne 2 : largeurs

        # 2. Configuration du graphique
        plt.figure(7)
        plt.plot(longueurs, largeurs, 'o', markersize=5, label=r'Largeur = $f(Longueur)$')

        # 3. Personnalisation avancée
        plt.title("Relation largeur/longueur du nez des kangourous", fontsize=14, pad=15)
        plt.xlabel('Longueur (mm)', fontsize=12)  # Unité ajoutée
        plt.ylabel('Largeur (mm)', fontsize=12)
        plt.grid(True, linestyle='--', alpha=0.4)

        # Affichage
        plt.legend()
        plt.show()


    def Q2_3(self):
        plt.figure(8)

        # Chargement des données
        data : np.ndarray = np.loadtxt("kangourous.txt")

        # 1. Création de l'échantillonnage
        longueurs = data[:, 0]  # Colonne 1 : longueurs
        largeurs = data[:, 1]   # Colonne 2 : largeurs

        # 1. Calculer la régression: y = a*x + b
        a, b = np.polyfit(longueurs, largeurs, deg=1)

        # 2. Tracer les données
        plt.plot(longueurs, a*longueurs + b, 'r-', label=f'Régression: y = {a:.2f}x + {b:.2f}')
        plt.grid(True)

        plt.title("La régression linéaire des données sur les nez des kangourous", fontsize=14, pad=15)

        # Affichage
        plt.legend()
        plt.show()


    def Q2_4(self):
        plt.figure(9)

        # Chargement des données
        data = np.loadtxt("kangourous.txt")

        # 1. Création de l'échantillonnage
        longueurs = data[:, 0]  # Colonne 1 : longueurs
        largeurs = data[:, 1]   # Colonne 2 : largeurs
        a, b = np.polyfit(longueurs, largeurs, deg=1)

        # 2. Configuration du graphique
        plt.plot(longueurs, largeurs, 'o', markersize=5, label=r'Largeur = $f(Longueur)$')
        plt.plot(longueurs, a*longueurs + b, 'r-', label=f'Régression: y = {a:.2f}x + {b:.2f}')
        plt.grid(True)

        # 3. Personnalisation avancée
        plt.title("Relation largeur/longueur et régression linéaire des nez des kangourous", fontsize=11, pad=15)
        plt.xlabel('Longueur (mm)', fontsize=12)  # Unité ajoutée
        plt.ylabel('Largeur (mm)', fontsize=12)
        plt.grid(True, linestyle='--', alpha=0.4)

        # Affichage
        plt.legend()
        plt.show()


    def Q2_5(self):
        # Chargement des données
        data = np.loadtxt("kangourous.txt")

        # 1. Création de l'échantillonnage
        longueurs = data[:, 0]  # Colonne 1 : longueurs
        largeurs = data[:, 1]  # Colonne 2 : largeurs

        # Construction de la matrice X (avec colonne de 1 pour l'intercept)
        X = np.column_stack([np.ones_like(longueurs), longueurs])    # X = [[1, x1], [1, x2], ...]

        # Résolution des équations normales : w = (X^T X)^{-1} X^T y
        XTX = X.T @ X           # Matrice X^T X
        XTy = X.T @ largeurs    # Vecteur X^T y
        intercept, pente = np.linalg.solve(XTX, XTy)   # Résolution du système linéaire

        print(f"Régression: largeur = {pente:.3f} × longueur + {intercept:.3f}")

        # Comparaison avec np.polyfit
        a_polyfit, b_polyfit = np.polyfit(longueurs, largeurs, deg=1)
        print(f"Vérification (polyfit): largeur = {a_polyfit:.3f} × longueur + {b_polyfit:.3f}")


    def Q2_6(self):
        # Chargement des données
        data = np.loadtxt("kangourous.txt")

        # 1. Création de l'échantillonnage
        longueurs = data[:, 0]  # Colonne 1 : longueurs
        largeurs = data[:, 1]  # Colonne 2 : largeurs

        # Paramètres de la régression (obtenus précédemment)
        pente, intercept = np.polyfit(longueurs, largeurs, deg=1)   # Exemple (remplacez par vos valeurs exactes)

        # Prédictions du modèle
        largeurs_predites = pente * longueurs + intercept

        # Calcul des résidus
        residus = np.abs(largeurs - largeurs_predites)

        somme = np.sum(residus * residus)

        print(f"La liste des résidus :\n\t{residus}\n")
        print(f"Le résidus : {somme}\n")


    def Q2_7(self):
        # Oui, il existe une forte corrélation entre la longueur
        # et la largeur du nez des kangourous, comme le montrent :
        #
        # 1. Régression linéaire :
        #    Votre équation de régression `largeur = 0.288 × longueur + 46.451`
        #    indique une relation proportionnelle positive (pente = 0.288).
        #
        # 2. Résidus :
        #    Les résidus calculés (ex: `[19.39, -5.36, 8.23, ...]`) sont dispersés autour
        #    de 0 sans tendance claire, ce qui confirme que le modèle linéaire est adapté.
        #
        # 3. Coefficient de Pearson (implicite):
        #    Une pente significativement non nulle (0.288) et des résidus
        #    aléatoires suggèrent une corrélation notable.
        #
        # Conclusion :
        #     Les données soutiennent une relation linéaire forte entre ces
        #     deux variables. Pour quantifier précisément la force de cette
        #     corrélation, calculez le coefficient de Pearson comme montré précédemment.
        pass





if __name__ == '__main__':
    reponse = Reponse()

    ### Exercice 1 – Découverte des différents modules de Python
    # 1.1) Ouvrir Pyzo et créer un fichier de code TP1.py.
    # Importer les deux modules : numpy et matplotlib.pyplot.
    # import numpy as np
    # import matplotlib.pyplot as plt

    # 1.2) Tracer la fonction racine entre 0 et 10 avec un pas de 1.
    reponse.Q1_2()

    # 1.3) Regarder l’utilisation des fonctions plt.figure(), plt.clf() et plt.show().
    reponse.Q1_3()

    # 1.4) Tracer les fonctions racine et x2 sur la même figure, puis sur des figures différentes.
    reponse.Q1_4()

    # 1.5) Exporter le graphe réalisé au format .png. Il y a deux façons de procéder.
    reponse.Q1_5()

    # 1.6) Quelle est la syntaxe de création de fonction ? Créer une fonction qui somme deux éléments.
    reponse.Q1_6()

    # 1.7) écrire en Python la matrice
    # 1 −1 2
    # 4 −6 12
    # −1 −5 12
    reponse.Q1_7()

    # 1.8) Additionner et multiplier cette matrice à elle-même.
    # Comment effectuer une multiplication terme à terme ?
    reponse.Q1_8()

    # 1.9) Calculer le déterminant de la matrice et son inverse.
    reponse.Q1_9()

    # 1.10) Extraire la première ligne et sommer ses éléments.
    # Calculer le vecteur des sommes lignes par ligne.
    reponse.Q1_10()

    # 1.11) Appliquer la fonction Cosinus sur une de vos matrices,
    # qu’observez-vous ?
    reponse.Q1_11()





    # Exercice 2 – Manipulation de données
    # 2.1) Importer les données du fichier ”kangourous.txt” dans une matrice.
    # Ce fichier contient la taille du nez de différents kangourous gris.
    # La longueur est en première colonne, la largeur en deuxième colonne.
    reponse.Q2_1()

    # 2.2) Tracer la largeur en fonction de la longueur. Comment pré-traiter
    # les données pour que le graphique soit lisible ?
    reponse.Q2_2()

    # 2.3) Calculer une régression linéaire sur les données en utilisant la fonction np.polyfit().
    reponse.Q2_3()

    # 2.4) Tracer sur la même figure et le même graphe les données brutes ainsi
    # que la droite des moindres carrés. Ajouter au graphe un titre et des noms d’axes.
    reponse.Q2_4()

    # 2.5) Calculer une régression linéaire sur les données en
    # résolvant avec Python les équations normales.
    reponse.Q2_5()

    # 2.6) Calculer les résidus entre la fonction obtenue par
    # régression linéaire et les données brutes.
    reponse.Q2_6()

    # 2.7) Est-ce qu’il y a une forte corrélation entre
    # la longueur et la largeur d’un nez de kangourou ?
    reponse.Q2_7()
