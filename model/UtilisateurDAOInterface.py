class UtilisateurDAOInterface:
    """Interface pour le DAO Utilisateur"""

    def verifyUser(self, username, password):
        """ Vérifie si l'utilisateur avec le nom d'utilisateur et le mot de passe donnés existe """
        pass

    def createUser(self, username, password):
        """ Crée un nouvel utilisateur avec le nom d'utilisateur et le mot de passe donnés """
        pass