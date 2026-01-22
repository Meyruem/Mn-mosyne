from app.model.UtilisateurDAO import UtilisateurDAO

class UtilisateurService:

    def __init__(self):
        self.dao = UtilisateurDAO()

    def verifier_connexion(self, username, password):
        """
        Tente de connecter un utilisateur.
        Retourne l'objet Utilisateur si succès, None sinon.
        """
        if not username or not password:
            return None
            
        return self.dao.verifyUser(username, password)

    def creer_compte(self, username, password):
        """
        Tente de créer un nouvel utilisateur.
        Ajoute une couche de validation avant d'appeler le DAO.
        """
        if not username or len(username.strip()) == 0:
            return False, "Le nom d'utilisateur ne peut pas être vide."
            
        if not password or len(password) < 4:
            return False, "Le mot de passe doit contenir au moins 4 caractères."

        nouvel_utilisateur = self.dao.createUser(username, password)

        if nouvel_utilisateur:
            return True, "Compte créé avec succès."
        else:
            return False, "Ce nom d'utilisateur existe déjà."

    def est_admin(self, utilisateur):
        """
        Vérifie si l'utilisateur a des droits d'administration.
        """
        if utilisateur and hasattr(utilisateur, 'role'):
            return utilisateur.role == 'admin'
        return False