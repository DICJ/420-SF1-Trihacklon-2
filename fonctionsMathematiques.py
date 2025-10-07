class FonctionsMathematiques:
        
    def fizzbuzz(n: int) -> str:
        """
        ★★
        Génère une chaîne de caractères qui contient tous les nombres de 1 à n, dans lesquels
        les multiples de 3 sont remplacés par "Fizz", les multiples de 5 sont remplacés par "Buzz"
        et les multiples de 3 et 5 sont remplacés par "FizzBuzz".
        Chaque nombre est séparé par un espace.
        
        Si le nombre entré est inférieur à 1, la chaîne retournée est la chaîne vide.
        
        Parameters : 
            n (int) : Un nombre entier
        
        Examples :
            17 -> "1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz 16 17"
        
        Returns :
            La liste FizzBuss de n

        """
        pass


    def table_de_multiplication(n: int) -> str:
        """
        ★★
        Génère la table de multiplication pour un entier.
        La table de multiplication est constituée des multiplications du nombre par 1, 2, 3, ..., 12.
        La table doit avoir un calcul par ligne.
        
        Parameters : 
            n(int) : Le nombre
        
        Examples : pour 5
            5 x 1 = 5
            5 x 2 = 10
            5 x 3 = 15
            5 x 4 = 20
            5 x 5 = 25
            5 x 6 = 30
            5 x 7 = 35
            5 x 8 = 40
            5 x 9 = 45
            5 x 10 = 50
            5 x 11 = 55
            5 x 12 = 60

        Returns :
            La table de multiplication de n
        """
        pass


    def moyenne_de_deux_nombres(a: float, b: float) -> float:
        """
        ★
        Trouve la moyenne de deux nombres à virgule.

        Parameters:
            a(float) : un nombres à virgule
            b(float) : un nombres à virgule
        
        Examples:
            1.5, 3.9 -> 2.7
            1.0, 2.0 -> 1.5

        Returns:
            La moyenne de a et b
        """
        pass


    def moyenne_de_deux_nombres_entiers(a: int, b: int) -> float:
        """
        ★
        Trouve la moyenne de deux entiers.
        
        Parameters:
            a(int) : un entier
            b(int) : un entier
        
        Examples : 
            1, 3 -> 2
            1, 2 -> 1.5

        Returns:
            La moyenne de a et b
        """
        pass

    def plus_grand_de_trois_nombres(a: float, b: float, c: float) -> float:
        """
        ★★
        Trouve le plus grand de trois nombres.

        Parameters:
            a(float) : Un nombre à virgule
            b(float) : Un nombre à virgule
            c(float) : Un nombre à virgule
        
        Examples:
            1, 2, 3 -> 3
            -10, -2, -555 -> -2

        Returns:
            Le plus grand des trois entiers
        """
        pass

    def est_strictement_entre(n: int, a: int, b: int) -> bool:
        """
        ★
        Détermine si n est entre strictement entre a et b ou entre b et a

        Parameters:
            n(int) : Le nombre à vérifier
            a(int) : La borne 1
            b(int) : La borne 2
        
        Examples:
            10, 0, 40 -> True
            10, 40, 0 -> True
            40, 0, 40 -> False
            -10, 0, 40 -> False

        Returns:
            vrai si n est strictement entre a et b, faux sinon
        """
        pass


    def est_divisible(n: int, d: int) -> bool:
        """
        ★
        Détermine si un entier est divisible par un autre sans reste.
        0 ne divise aucun entier.

        Parameters:
            n(int) : Un entier
            d(int) : Le diviseur

        Example:
            46 est divisible par 2
            47 n'est pas divisible par 2
            46 n'est pas divisible par 0

        Returns:
            Vrai si n est divisible par d, faux sinon.
        """
        pass

    def est_pair(n: int) -> bool:
        """
        ★
        Détermine si un entier est pair (c'est à dire s'il est divisible par 2).

        Parameters:
            n(int) : Un entier

        Examples:
            46 est pair
            47 n'est pas pair

        Returns:
            True si n est pair, False sinon.
        """
        pass

    def est_impair(n: int) -> bool:
        """
        ★
        Détermine si un entier est impair (c'est à dire s'il n'est pas divisible par 2).

        Parameters:
            n(int) : Un entier

        Examples:
            46 n'est pas impair
            47 est impair

        Returns:
            True si n est impair, False sinon.
        """
        pass

    def est_positif(n: int) -> bool:
        """
        ★
        Détermine si un entier est positif (strictement supérieur à 0).

        Parameters:
            n(int) : Un entier

        Examples:
            46 est positif
            -9 n'est pas positif
            0 n'est pas positif

        Returns:
            Vrai si n est positif, faux sinon.
        """
        pass

    def racine_carree(n: int) -> int:
        """
        ★★
        Racine carrée entière de n.
        Si l'entier a une racine non-entière, la fonction retourne le plus grand entier plus petit que la racine.
        Un entier négatif n'a pas de racine réelle, dans ce cas, la fonction retourne 0
        
        Parameters:
            n(int) : Un entier

        Example: 
            La racine de 16 est 4
            La racine de 15 est 3
            La racine de -1938 est 0

        Returns:
            La racine carrée entière de n
        """
        pass


    def valeur_absolue(n: int) -> int:
        """
        ★
        Valeur absolue d'un entier.
        La valeur absolue d'un entier est égale à lui-même s'il est positif, et sa négation s'il est négatif

        Parameters:
            n(int) : Un entier

        Example: 
            La valeur absolue de 9 est 9
            La valeur absolue de -9 est 9

        Returns:
            La valeur absolue de n
        """
        pass


    def somme_1_a_n(n: int) -> int:
        """
        ★
        Somme des entiers de 1 à n. 
        Si n est inférieur à 1, la fonction retourne 0

        Parameters:
            n(int) : Un entier
        
        Example: 
            La somme de 1 à 5 est 15 (1 + 2 + 3 + 4 + 5)
            La somme de 1 à -5 est 0

        Returns:
            La somme des entiers de 1 à n
        """
        pass


    def pgcd(a: int, b: int) -> int:
        """
        ★★
        Retourne le plus grand commun diviseur entre deux entiers.
        Si b est nul, alors la fonction retourne a.

        Parameters:
            a(int) : Un entier
            b(int) : Un entier

        Examples: 
            10, 15 -> 5
            31, 7 -> 1

        Returns:
            Le plus grand commun diviseur entre deux entiers.
        """
        pass


    def ppcm(a: int, b: int) -> int:
        """
        ★★
        Retourne le plus petit commun multiple entre deux entiers.

        Parameters:
            a(int) : un entier
            b(int) : un entier

        Example: 
            10, 15 -> 30
            3, 7 -> 21
        
        Returns:
            Le plus petit commun multiple entre deux entiers.
        """
        pass


    def est_premier(n: int) -> bool:
        """
        5★
        Détermine si un nombre est premier ou non. Un nombre est premier si
        ses seuls facteurs sont 1 et lui-même.

        Si le nombre est inférieur ou égal à 1, retourner faux.

        Parameters:
            n(int) : un entier

        Example:
            13 est premier
            14 n'est pas premier (14 = 7 * 2)

        Returns:
            Vrai si n est premier, faux sinon
        """
        pass


    def est_semi_premier(n: int) -> bool:
        """
        5★
        Détermine si un nombre est semi-premier. Un nombre est semi-premier s'il a
        exactement 2 facteurs premiers.

        Parameters:
            n(int) : Un entier
        
        Example: 
            299 est semi-premier (299 = 13 * 23)
            300 n'est pas semi-premier (il a trop de facteurs)

        Returns:
            Vrai si n est semi-premier, faux sinon
        """
        pass


    def est_semi_premier_avec_facteurs(n: int) -> tuple[bool, int, int]:
        """
        ★★★
        Détermine si un nombre est semi-premier. Un nombre est semi-premier s'il a
        exactement 2 facteurs premiers.
        Si le nombre est semi-premier, la fonction donne en plus ses deux facteurs premiers

        Parameters:
            n(int) : Un entier
        
        Examples: 
            299 est semi-premier (299 = 13 * 23)
            300 n'est pas semi-premier (il a trop de facteurs)

        Returns:
            Un tuple (est_semi_premier, p, q) où est_semi_premier est vrai si n est semi-premier,
            et p et q sont les deux facteurs premiers de n.

            Si n n'est pas semi-premier, p et q peuvent prendre n'importe quelle valeur.
        """
        pass


    def est_jumeau(n: int) -> bool:
        """
        ★★
        Détermine si un nombre est un jumeau. Un nombre n est jumeau s'il est premier
        et que n - 2 ou n + 2 sont premiers.

        Parameters:
            n(int) : Un entier

        Example: 
            29 est jumeau (avec 31)
            31 est juneau (avec 29)

        Returns:
            Vrai si n est jumeau, faux sinon
        """
        pass

    def est_premier_sophie_germain(n: int) -> bool:
        """
        ★★
        Détermine si un nombre est un premier de Sophie Germain.
        Un nombre n est un premier de Sophie Germain si :
        Il est premier et
        2 * n + 1 est premier

        Parameters:
            n(int) : Un entier

        Examples : 
            2 est premier de Sophie Germain (Avec 5)
            293 est premier de Sophie Germain (Avec 587)

        Returns:
            Vrai si n est un premier de Sophie Germain, faux sinon
        """
        pass

    def est_premier_sur(n: int) -> bool:
        """
        ★★
        Détermine si un nombre est un premier sûr
        Un nombre n est un premier sûr si :
        Il est premier et (n - 1) / 2 est premier

        Parameters:
            n(int) : Un entier

        Example:
            5 est premier sûr (Avec 2)
            587 est premier sûr (Avec 293)
        
        Returns:
            Vrai si n est un premier sûr, faux sinon
        """
        pass

    def syracuse(n: int) -> int:
        """
        ★★★
        À partir de n, Retourne le nombre d'étapes dans la suite de Syracuse pour atteindre 1

        La suite de syracuse part d'un nombre n et effectue les étapes suivantes :
            Si n est pair : diviser par 2
            Sinon : multiplier par 3 et ajouter 1
        La suite semble toujours se rendre à 1.

        si n est négatif ou nul, la fonction retourne -1.

        Parameters:
            n(int) : Un entier

        Example: 
            6 -> 3, 10, 5, 16, 8, 4, 2, 1 -> 8 étapes
        
        Returns:
            Le nombre d'étapes pour atteindre 1 dans la suite de Syracuse à partir de n.
        """
        pass


    def factorielle(n: int) -> int:
        """
        ★★
        Calcule la factorielle de n. Ceci donne des grands nombres, donc la fonction
        retourne un int Python.
        Si n est inférieur à 0, sa factorielle est 0.
        Si n est égal à 0, sa factorielle est 1.
        Sinon, sa factorielle est donnée par : n * (n - 1) * (n - 2) * ... * 1

        Parameters:
            n(int) : Un entier
        
        Example: 
            3 -> 3 * 2 * 1 = 6
            6 -> 6 * 5 * 4 * 3 * 2 * 1 = 720
            -4 -> 0
        
        Returns: 
            La factorielle de n
        """
        pass


    def est_dans_fibonacci(n: int) -> bool:
        """
        ★★★
        Détermine si un nombre apparait dans la suite de Fibonacci.
        La suite de fibonacci est la suivante :
        0, 1, 1, 2, 3, 5, 8, 13, ...
        Chaque élément est la somme des deux précédents

        Parameters:
            n(int) : Un entier

        Example:
            2 est dans fibonacci
            4 n'est pas dans fibonacci
        
        Returns:
            Vrai si n est dans fibonacci, faux sinon
        """
        pass


    def est_dans_fibonacci_avec_position(n: int) -> tuple[bool, int]:
        """
        ★★★
        Détermine si un nombre apparait dans la suite de Fibonacci. S'il l'est, la
        fonction retourne la position du nombre dans la suite.

        La suite de fibonacci est la suivante :
        0, 1, 1, 2, 3, 5, 8, 13, ...
        Chaque élément est la somme des deux précédents

        Parameters:
            n(int) : Un entier
        
        Example:
            Le 2 est à la position 3.

        Returns:
            Un tuple (est_dans_fibonacci, position) où est_dans_fibonacci est vrai si n est dans fibonacci,
            et position est la position de n dans la suite de Fibonacci (0-indexée).

            Si n n'est pas dans fibonacci, position peut prendre n'importe quelle valeur.
        """
        pass