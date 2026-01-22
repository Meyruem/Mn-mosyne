from app.model.DepartementDAO import DepartementDAO

class DepartementService:
    """
    Service gérant la logique métier liée aux Départements.
    Utilisé par les contrôleurs pour afficher les listes déroulantes ou les infos d'un département.
    """

    def __init__(self):
        self.dao = DepartementDAO()

    def get_all_departements(self):
        """
        Récupère la liste de tous les départements pour l'affichage.
        """
        return self.dao.findAll()

    def get_departement_by_acronyme(self, acronyme):
        """
        Permet de retrouver un département par son acronyme (ex: 'INFO', 'GEA').
        Utile si par exemple l'URL utilise un acronyme : /consultation/INFO/2023
        """
        if not acronyme:
            return None
        return self.dao.findByAcronyme(acronyme)

    def get_departement_by_id(self, id_departement):
        """
        Récupère un département par son seul ID
        """
        return self.dao.findById(id_departement)

