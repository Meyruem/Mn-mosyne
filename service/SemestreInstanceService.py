from app.model.SemestreInstanceDAO import SemestreInstanceDAO
from operator import attrgetter

class SemestreInstanceService:

    def __init__(self):
        self.dao = SemestreInstanceDAO()

    def get_all_semestres(self):
        """
        Récupère la liste complète de tous les semestres enregistrés.
        """
        return self.dao.findAll()

    def get_semestre_by_id(self, id_formsemestre):
        """
        Récupère un semestre spécifique par son ID.
        """
        if not id_formsemestre:
            return None
        return self.dao.findById(id_formsemestre)


    def get_semestres_by_formation_et_annee(self, id_formation, annee_scolaire):
        """
        Récupère les semestres d'une formation précise pour une année donnée.
        Exemple : Récupérer le S1 et S2 du BUT INFO pour l'année 2022.  
        """
        tous_semestres = self.dao.findAll()
        
        resultats = []
        
        for s in tous_semestres:
            # On vérifie si c'est la bonne formation ET la bonne année
            if s.id_formation == id_formation and str(s.annee_scolaire) == str(annee_scolaire):
                resultats.append(s) # Si oui, on l'ajoute à notre liste
        
        # On trie la liste finale par numéro de semestre : convertie (S3,S1,S2) -> (S1,S2,S3)
        resultats.sort(key=attrgetter('numero_semestre'))
        # attrgetter sert à récupérer automatiquement la valeur d'une variable précise (ici numero_semestre).
        return resultats

    def get_annees_disponibles(self):
        """
        Retourne la liste des années scolaires distinctes présentes en base.
        Utile pour remplir la liste déroulante "Choisir une année" sur le site.
        """
        semestres = self.dao.findAll()
        annees = set(s.annee_scolaire for s in semestres)
        return sorted(list(annees), reverse=True) # Du plus récent au plus ancien

    def get_semestres_pairs(self, id_formation, annee_scolaire):
        """
        Ne retourne que les semestres pairs (S2, S4, S6).
        C'est souvent à la fin de ces semestres que se prennent les décisions de passage (ADM, RED).
        """
        semestres = self.get_semestres_by_formation_et_annee(id_formation, annee_scolaire)
        return [s for s in semestres if s.numero_semestre % 2 == 0]