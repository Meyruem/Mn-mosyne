from app.model.FormationDAO import FormationDAO

class FormationService:

    def __init__(self):
        self.dao = FormationDAO()

    def get_all_formations(self):
        """
        Récupère la liste complète des formations disponibles.
        """
        return self.dao.findAll()

    def get_formation_by_id(self, id_formation):
        """
        Récupère une formation par son identifiant.
        """
        if not id_formation:
            return None
        return self.dao.findById(id_formation)

    def get_formation_by_acronyme(self, acronyme):
        """
        Recherche une formation par son acronyme (ex: 'BUT1-INFO').
        """
        if not acronyme:
            return None
        
        return self.dao.findByAcronyme(acronyme)

    def get_formations_by_departement(self, id_departement):
        """
        Retourne uniquement les formations liées à un département spécifique.
        Par exemple : Si id_departement correspond à 'INFO', cela renverra [BUT1 INFO, BUT2 INFO, BUT3 INFO].
        
        On effectue le filtrage ici en Python car le volume de données est faible.
        """
        toutes_formations = self.dao.findAll()
        # On filtre la liste pour ne garder que celles qui ont le bon id_departement
        return [f for f in toutes_formations if f.id_departement == id_departement]

    def get_dict_formations(self):
        """
        Retourne un dictionnaire {id: titre_complet}.
        Pratique pour afficher le nom complet à partir d'un ID.
        """
        formations = self.dao.findAll()
        return {f.id_formation: f.titre for f in formations}