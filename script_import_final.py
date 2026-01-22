import sqlite3
import json
import os
import re

# Configuration
DB_FILE = "mnemosyne.db"

# Cette ligne trouve le chemin exact du dossier où se trouve ce script
chemin_script = os.path.dirname(os.path.abspath(__file__))

# os.path.join permet de coller le chemin du dossier et le nom du fichier passé en paramètre
DOSSIER_DATA = os.path.join(chemin_script, "static", "data")

# On indique le lieu où doit apparaître le fichier .db
DB_FILE = os.path.join(chemin_script, "mnemosyne.db")

def get_db_connection():
    # On se connecte au fichier 
    conn = sqlite3.connect(DB_FILE)
    return conn

def initialiser_bdd():  
    # On se connecte
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # On crée les tables si elles n'existent pas
    script_creation = """
    CREATE TABLE IF NOT EXISTS DEPARTEMENT (
        id_departement INTEGER PRIMARY KEY,
        acronyme TEXT
    );

    CREATE TABLE IF NOT EXISTS FORMATION (
        id_formation INTEGER PRIMARY KEY,
        id_departement INTEGER NOT NULL,
        acronyme TEXT,
        titre TEXT,
        FOREIGN KEY (id_departement) REFERENCES DEPARTEMENT(id_departement)
    );

    CREATE TABLE IF NOT EXISTS SEMESTRE_INSTANCE (
        id_formsemestre INTEGER PRIMARY KEY,
        id_formation INTEGER NOT NULL,
        numero_semestre INTEGER NOT NULL,
        annee_scolaire INTEGER NOT NULL,
        modalite TEXT,
        date TEXT, 
        FOREIGN KEY (id_formation) REFERENCES FORMATION(id_formation)
    );

    CREATE TABLE IF NOT EXISTS ETUDIANT (
        id_etudiant TEXT PRIMARY KEY,
        code_nip TEXT,
        code_ine TEXT
    );

    CREATE TABLE IF NOT EXISTS PARCOURS (
        id_etudiant TEXT,
        id_formsemestre INTEGER,
        decision_annee TEXT,
        decision_semestre TEXT,
        etat_inscription TEXT,
        PRIMARY KEY (id_etudiant, id_formsemestre),
        FOREIGN KEY (id_etudiant) REFERENCES ETUDIANT(id_etudiant),
        FOREIGN KEY (id_formsemestre) REFERENCES SEMESTRE_INSTANCE(id_formsemestre)
    );
    """
    cursor.executescript(script_creation)
    conn.commit()
    
    # On ferme la connexion
    conn.close()
    print("Insert fait !")

def importer_departements():
    print("Import des Départements")
    try:
        # On se connecte
        conn = get_db_connection()
        cursor = conn.cursor()

        # On met le chemin vers le fichier dans une variable
        chemin_fichier = os.path.join(DOSSIER_DATA, "departements.json") # os.path.join permet de coller le chemin du dossier et le nom du fichier passé en paramètre
        
        # On ouvre et on lit le JSON
        with open(chemin_fichier, 'r', encoding='utf-8') as f:
            data_json = json.load(f)

        # On utilise OR IGNORE pour ne pas planter si l'ID existe déjà 
        sql = "INSERT OR IGNORE INTO DEPARTEMENT (id_departement, acronyme) VALUES (?, ?)"
        
        nb_ligne = 0
        for dept in data_json:
            # On récupère les valeurs du JSON qu'on a besoin pour remplir la table DEPARTEMENT
            valeurs = (
                dept['id'], 
                dept['acronym']
            )
            
            # On exécute l'insertion avec les valeurs qu'on a récupéré
            cursor.execute(sql, valeurs)
            nb_ligne += 1

        conn.commit()
        print(f" Importation réussi : {nb_ligne} départements ont été importés !")

        # On ferme la connexion
        cursor.close()
        conn.close()

    # On gère les potentielles erreurs
    except Exception as e:
        print(f"Une erreur est survenue : {e}")

def importer_formations():
    print("Import des Formations")
    try:
        # On se connecte
        conn = get_db_connection()
        cursor = conn.cursor()

        # On met le chemin vers le fichier dans une variable
        chemin_fichier = os.path.join(DOSSIER_DATA, "formations.json") # os.path.join permet de coller le chemin du dossier et le nom du fichier passé en paramètre
                
        # On ouvre et on lit le JSON
        with open(chemin_fichier, 'r', encoding='utf-8') as f:
            data_json = json.load(f)

        # On utilise OR IGNORE pour ne pas planter si l'ID existe déjà
        sql = "INSERT OR IGNORE INTO FORMATION (id_formation, id_departement, acronyme, titre) VALUES (?, ?, ?, ?)"
        
        nb_lignes = 0
        for formation in data_json:
            # On vérifie que la formation séléctionnée est bien un BUT
            if "BUT" in formation['acronyme'] :
                # On récupère les valeurs du JSON qu'on a besoin pour remplir la table FORMATION
                valeurs = (
                    formation['id'], 
                    formation['dept_id'], 
                    formation['acronyme'],
                    formation['titre']
                )
                
                # On exécute l'insertion avec les valeurs qu'on a récupéré
                cursor.execute(sql, valeurs)
                nb_lignes += 1

        conn.commit()
        print(f" Importation réussi : {nb_lignes} formations ont été importés !")

        # On ferme la connexion
        cursor.close()
        conn.close()
        
    # On gère les potentielles erreurs
    except Exception as e:
        print(f"Une erreur est survenue : {e}")  

def importer_semestres():
    print("Import des Semestres")
    try:
        # On se connecte
        conn = get_db_connection()
        cursor = conn.cursor()

        # On utilise OR IGNORE pour ne pas planter si l'ID existe déjà
        sql = "INSERT OR IGNORE INTO SEMESTRE_INSTANCE(id_formsemestre, id_formation, numero_semestre, annee_scolaire, modalite, date) VALUES (?, ?, ?, ?, ?, ?)"

        # On liste tous les fichiers du dossier
        liste_fichiers = os.listdir(DOSSIER_DATA)
        nb_lignes = 0

        # On boucle sur chaque fichier
        for nom_fichier in liste_fichiers:
            # On ne traite que les bons fichiers (les fichiers commençant par formsemestres)
            if nom_fichier.startswith("formsemestres"):
                
                chemin_complet = os.path.join(DOSSIER_DATA, nom_fichier) # os.path.join permet de coller le chemin du dossier et le nom du fichier passé en paramètre
                # print(f"Traitement du fichier suivant :  {nom_fichier}")

                with open(chemin_complet, 'r', encoding='utf-8') as f:
                    data_json = json.load(f)
                
                # On récupère les valeurs du JSON qu'on a besoin pour remplir la table SEMESTRE_INSTANCE
                for semestre in data_json :
                    valeurs = (
                        semestre['id'],
                        semestre['formation_id'],
                        semestre['semestre_id'],
                        semestre['annee_scolaire'],
                        semestre['modalite'],
                        semestre['date_debut']
                    )
                    # On exécute l'insertion avec les valeurs qu'on a récupéré
                    cursor.execute(sql,valeurs)
                    nb_lignes += 1

        conn.commit()
        print(f" Importation réussi : {nb_lignes} semestres ont été importés !")
        
        # On ferme la connexion
        cursor.close()
        conn.close()

    # On gère les potentielles erreurs
    except Exception as e:
       print(f"Une erreur est survenue : {e}")

def importer_etudiants():
    print("Import des Etudiants")
    try:
        # On se connecte
        conn = get_db_connection()
        cursor = conn.cursor()

        # On utilise OR IGNORE pour ne pas planter si l'ID existe déjà
        sql = "INSERT OR IGNORE INTO ETUDIANT (id_etudiant, code_nip, code_ine) VALUES (?, ?, ?)"
        
        # On liste tous les fichiers du dossier
        liste_fichiers = os.listdir(DOSSIER_DATA)
        nb_lignes = 0

        # On boucle sur chaque fichier
        for nom_fichier in liste_fichiers:
            # On ne traite que les bons fichiers (les fichiers commençant par decision_jury)
            if nom_fichier.startswith("decisions_jury"):
                
                chemin_complet = os.path.join(DOSSIER_DATA, nom_fichier) # os.path.join permet de coller le chemin du dossier et le nom du fichier passé en paramètre
                # print(f"Traitement de {nom_fichier}...")

                with open(chemin_complet, 'r', encoding='utf-8') as f:
                    data_json = json.load(f)
        
                for etudiant in data_json:
                    # On récupère les valeurs du JSON qu'on a besoin pour remplir la table ETUDIANT
                    valeurs = (
                        etudiant['etudid'], 
                        etudiant['code_nip'],
                        etudiant['code_ine']
                    )
                    
                    # On exécute l'insertion avec les valeurs qu'on a récupéré
                    cursor.execute(sql, valeurs)
                    nb_lignes += 1

        conn.commit()
        print(f" Importation réussi : {nb_lignes} étudiants ont été importés !")

        # On ferme la connexion
        cursor.close()
        conn.close()

    # On gère les potentielles erreurs
    except Exception as e:
        print(f"Une erreur est survenue : {e}")

def importer_parcours():
    print("Import des Parcours")
    try:
        # On se connecte
        conn = get_db_connection()
        cursor = conn.cursor()

        # On utilise OR IGNORE pour ne pas planter
        sql = """INSERT OR IGNORE INTO PARCOURS (id_etudiant, id_formsemestre, decision_annee, decision_semestre, etat_inscription) 
                 VALUES (?, ?, ?, ?, ?)"""

        liste_fichiers = os.listdir(DOSSIER_DATA)
        nb_lignes = 0

        for nom_fichier in liste_fichiers:
            if nom_fichier.startswith("decisions_jury"):
                
                # Récupération ID Semestre qui se trouve dans le titre du fichier
                id = re.search(r"_fs_(\d+)_", nom_fichier) # Ici, \d+ désigne tout les chiffres qui se trouvent entre le premier '_' et celui qui se trouve à la fin
                if id:
                    id_semestre = id.group(1)
                else:
                    continue 

                chemin_complet = os.path.join(DOSSIER_DATA, nom_fichier)
                with open(chemin_complet, 'r', encoding='utf-8') as f:
                    data_json = json.load(f)

                for etud in data_json:
                    valeurs = (
                        etud['etudid'],
                        id_semestre,
                        etud['annee'].get('code') if etud['annee'] else None, # Si etud['annee'] n'est pas vide on prend code
                        etud['semestre'].get('code') if etud['semestre'] else None, # Si etud['semestre'] n'est pas vide on prend code
                        etud['etat']
                    )
                    
                    cursor.execute(sql, valeurs)
                    nb_lignes += 1

        conn.commit()
        print(f"Importation réussie : {nb_lignes} parcours créés.")
        
        # On ferme la connexion
        cursor.close()
        conn.close()

    except Exception as e:
        print(f"Une erreur est survenue : {e}")

if __name__ == "__main__":
    print("DEMARRAGE DE L'IMPORTATION ")
    
    # On lance les fonctions dans l'ordre
    try:
        # On crée les tables
        initialiser_bdd()
        
        #On lance les importations
        importer_departements()
        importer_formations()
        importer_semestres()
        importer_etudiants()
        importer_parcours()
        print("TOUT A ETE IMPORTE AVEC SUCCES DANS 'mnemosyne.db' !")

    #On gère les potentielles erreurs   
    except Exception as e:
        print(f"\n Le programme s'est arrêté à cause d'une erreur : {e}")