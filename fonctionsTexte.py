class FonctionsTexte:
    def ToujoursOui() -> str:
        """
        ★
        Retourne toujours le mot Oui
        
        Returns:
            Oui
        """
        pass

    def CreerNom(prenom:str, nom:str) -> str:
        """
        ★
        Crée un nom complet à partir d'un prénom et d'un nom

        Parameters:
            prenom(str) : Le prénom
            nom(str) : Le nom

        Example:
            "Bob", "Boucher" -> "Bob Boucher"
        """
        pass

    def Bonjour(langue:str) -> str:
        """
        ★
        Retourne la formule de salutations selon la langue demandée

        Parameters:
            langue(str) : La langue de la salutation ("fr", "en", "es")
        
        Examples : 
            "fr" -> "Bonjour"
            "en" -> "Hello"
            "es" -> "Hola"
            Autre -> "Bonjour" (par défaut)

        Returns:
            La salutation dans la langue demandée
        """
        pass

    def RepeterMotNFois(mot:str, n:int) -> str:
        """
        ★
        Répète le mot donné n fois, séparé par des virgules
        Si n est inférieur à 1, la fonction retourne une chaîne vide.

        Parameters:
            mot(str) : Le mot à répéter
            n(int) : Le nombre de répétitions

        Example:
            Patate, 3 -> Patate,Patate,Patate
        
        Returns:
            La chaîne de caractères avec le mot répété n fois, séparé par des virgules
        """
        pass

    def CreerPhrase(prenom:str, nom:str, genre:str, droitier:bool, age:int) -> str:
        """
        ★★
        Retourne une phrase qui décrit une personne, et qui fait le décompte de son âge.
        Exemple : "Alice Blais est droitière. 6,5,4,3,2,1,0."
        
        La phrase doit être construite ainsi:
        Prénom Nom est droitier/gaucher/droitière/gauchère. age,age - 1,age - 2,...,3,2,1,0.
        Si le genre n'est pas binaire (ni F, ni M, retourner droitier/gaucher)

        Parameters:
            prenom(str) : Le prénom
            nom(str) : Le nom
            genre(str) : Le genre ('F' ou 'M' ou autre chose)
            droitier(bool) : Vrai si la personne est droitière, faux si gauchère
            age(int) : L'âge de la personne (>= 0)
        
        Exemples:
            "Alice", "Blais", 'F', true, 6 -> "Alice Blais est droitière. 6,5,4,3,2,1,0."
            "Bob", "Côté", 'M', false, 1 -> "Bob Côté est gaucher. 1,0."
            "Gina", "Lavoie", 'X', true, 3 -> "Gina Lavoie est droitier. 3,2,1,0."

        returns:
            La phrase décrivant la personne et son décompte d'âge
        """
        pass