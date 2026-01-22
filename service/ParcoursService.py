from app.model.ParcoursDAO import ParcoursDAO

class ParcoursService:

    def __init__(self):
        self.dao = ParcoursDAO()

    def get_historique_etudiant(self, id_etudiant):
        """
        Récupère tout l'historique d'un étudiant (S1, S2, S3...)
        """
        if not id_etudiant:
            return []
        return self.dao.findByEtudiant(id_etudiant)

    def get_parcours_semestre(self, id_formsemestre):
        """
        Récupère tous les parcours d'un semestre spécifique (ex: tous les étudiants du S2 2022).
        Indispensable pour calculer qui a réussi ou raté ce semestre.
        """
        tous = self.dao.findAll()
        # On ne garde que ceux qui correspondent au semestre demandé
        return [p for p in tous if str(p.id_formsemestre) == str(id_formsemestre)]

    def get_statistiques_promo(self, id_formsemestre):
        """
        Calcule automatiquement les stats pour un semestre donné.
        Retourne un dictionnaire simple, ex: {'ADM': 45, 'RED': 5, 'NAR': 2}
        Utile pour dessiner les graphiques
        """
        parcours_promo = self.get_parcours_semestre(id_formsemestre)
        stats = {}
        
        for p in parcours_promo:
            decision = p.decision_annee
            if decision:
                stats[decision] = stats.get(decision, 0) + 1
        
        return stats

    def get_etudiants_par_decision(self, code_decision):
        """
        Retrouve tous les étudiants qui ont eu une décision précise (ex: tous les "RED").
        """
        return self.dao.findByDecision(code_decision)

    def traduire_decision(self, code):
        """
        Transformer les codes techniques en texte lisible.
        """
        traductions = {
            "ADM": "Admis",
            "ADJ": "Admis par Jury",
            "ADC": "Admis par Compensation",
            "RED": "Redoublement",
            "NAR": "Non Admis (Réorientation)",
            "DEF": "Défaillant",
            "AJ":  "Ajourné"
        }
        return traductions.get(code, code)