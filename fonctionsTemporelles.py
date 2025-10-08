class FonctionsTemporelles:
    def creer_date(annee: int, mois: int, jour: int) -> str:
        """
        ★ 
        Crée une chaîne de caractère représentant la date sous format AAAA-MM-JJ
        Pas besoin de vérifier que les arguments forment une date valide.
        Pour cette fonction, vous pouvez supposer que l'année fournie a 4 caractères de long
        La fonction doit retourner une chaîne de caractères ayant exactement deux chiffres de mois
        et deux chiffres de jour.

        Parameters:
            annee(int) : L'année
            mois(int) : Le mois
            jour(int) : Le jour

        Exeaple:
            2025, 12, 41 -> "2025-12-31"
            2025, 1, 4 -> "2025-01-04"

        Returns:
            La date sous format AAAA-MM-JJ
        """
        pass

    def decrire_moment(heure: int) -> str:
        """
        ★
        Décrit le moment de la journée selon l'heure.
        La nuit est de 22h à 6h (exclu)
        L'avant-midi est de 6h à 12h (exclu)
        L'après-midi est de 12h à 18h (exlu)
        Le soir est de 18h à 22h (exclu)
        Minuit est représenté par 0

        Parameters:
            heure(int) : L'heure (0 à 23)

        Exemple:
            15 -> "Après-midi"
            22 -> "Nuit"
            45 -> "Invalide"

        Returns:
            Le moment de la journée correspondant à l'heure, ou "Invalide" si l'heure n'est pas valide
        """
        pass

    def heure_en_texte(heure: int, minutes: int) -> str:
        """
        ★★ 
        Crée une chaîne de caractère représentant l'heure sous format hh:mm
        Pas besoin de vérifier que les arguments forment une heure valide.
        La fonction doit retourner une chaîne de caractères ayant exactement deux chiffres d'heure
        et deux chiffres de minutes.

        Parameters:
            heure(int) : L'heure
            minutes(int) : Les minutes

        Example:
            12, 41 -> "12:41"
            1, 4 -> "01:04"

        Returns:
            L'heure sous format hh:mm
        """
        pass

    def quelle_heure_sera_t_il(heure_actuelle: int, minutes_actuelles: int, heures_a_ajouter: int, minutes_a_ajouter: int) -> str:
        """
        ★★★
        Retourne une chaîne de caractère représentant l'heure sous format hh:mm
        qu'il sera dans un nombre d'heures et de minutes.

        
        Paramètres:
            heure_actuelle(int) : L'heure actuelle
            minutes_actuelles(int) : Les minutes actuelles
            heures_a_ajouter(int) : Le nombre d'heures à ajouter
            minutes_a_ajouter(int) : Le nombre de minutes à ajouter

        Example:
            12, 41, 1, 20 -> "14:01"
            23, 59, 0, 1 -> "00:00"
        
        Returns:
            L'heure future sous format hh:mm
        """
        pass
