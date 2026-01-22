class Etudiant:
    
    def __init__(self, dico):
        self.id_etudiant = dico["id_etudiant"]
        self.code_nip = dico["code_nip"]
        self.code_ine = dico["code_ine"]