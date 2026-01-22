from app.model.EtudiantDAO import EtudiantDAO

class EtudiantService:
    """
    Service gérant les opérations liées aux étudiants.
    Il permet de récupérer les informations d'identité (INE, ID) des étudiants.
    """

    def __init__(self):
        self.dao = EtudiantDAO()

    def get_all_etudiants(self):
        """
        Retourne la liste de tous les étudiants enregistrés dans la base.
        """
        return self.dao.findAll()

    def get_etudiant_by_id(self, id_etudiant):
        """
        Récupère un objet Etudiant spécifique via son identifiant unique.
        Renvoie None si l'étudiant n'existe pas.
        """
        if not id_etudiant:
            return None
            
        return self.dao.findById(id_etudiant)

    def count_etudiants(self):
        """
        Retourne le nombre total d'étudiants dans la base.
        Utile pour afficher des statistiques.
        """
        liste = self.dao.findAll()
        return len(liste)

    def get_etudiant_INE(self, id_etudiant):
        """
        Donne le code INE d'un étudiant
        """
        etudiant = self.dao.findById(id_etudiant)
        if etudiant:
            # On retourne l'ID ou le NIP à défaut de nom pour l'instant
            return f"INE de l'étudiant: {etudiant.code_ine})"
        return "Étudiant inconnu"