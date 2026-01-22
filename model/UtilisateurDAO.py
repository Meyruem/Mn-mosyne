import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
import os
from .UtilisateurDAOInterface import UtilisateurDAOInterface
from .Utilisateur import Utilisateur

class UtilisateurDAO(UtilisateurDAOInterface):

    def __init__(self):
        self.databasename = 'mnemosyne.db'
        # Log du chemin absolu de la base de données
        db_path = os.path.abspath(self.databasename)
        print(f"DB PATH: {db_path}")
        print(f"DB EXISTS: {os.path.exists(db_path)}")

    def _generatePwdHash(self, password):
        """Génère un hash du mot de passe avec werkzeug.security"""
        return generate_password_hash(password)

		
    def getDbConnection(self):
        conn = sqlite3.connect(self.databasename)
        conn.row_factory = sqlite3.Row
        return conn

    def verifyUser(self, username, password):
        """ Vérifie si l'utilisateur avec le nom d'utilisateur et le mot de passe donnés existe """
        conn = self.getDbConnection()
        try : 
            user = conn.execute("SELECT * FROM utilisateur WHERE username = ? ", (str(username),)).fetchone()
            if user :
                # Pour vérifier que le mot de passe qui est haché correspond bien au mot de passe entré
                if check_password_hash(user["password"], password):
                    return Utilisateur(dict(user))
                
            return None # Au cas où l'utilisateur n'existe pas ou le mot de passe est incorrect
            
        finally :
            conn.close()

    def userExists(self, username):
        """ Vérifie si un username existe déjà en base """
        conn = self.getDbConnection()
        try:
            cursor = conn.execute("SELECT 1 FROM utilisateur WHERE username = ? LIMIT 1", (str(username),))
            exists = cursor.fetchone() is not None
            print(f"USER EXISTS CHECK: {username} -> {exists}")
            return exists
        except Exception as e:
            print(f"Erreur userExists: {e}")
            return False
        finally:
            conn.close()

    def createUser(self, username, password, role='admin'):
        """ Crée un nouvel utilisateur avec le nom d'utilisateur, le mot de passe et le rôle donnés """
        print(f"=== CREATE USER START ===")
        print(f"Username: {username}")
        print(f"Role: {role}")
        
        # Vérifier d'abord si l'utilisateur existe
        if self.userExists(username):
            print(f"❌ Username {username} existe déjà")
            return {'exists': True, 'error': 'Le nom d\'utilisateur existe déjà'}
        
        conn = self.getDbConnection()
        password_hashed = self._generatePwdHash(password) # Hachage du mot de passe avant de le stocker
        
        try :
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO utilisateur (username, password, role, created_at) 
                VALUES (?, ?, ?, datetime('now'))
            """, (str(username), str(password_hashed), str(role)))
            conn.commit()
            print(f"✅ Utilisateur {username} inséré en base")
            
            created_user = self.verifyUser(username, password)
            if created_user:
                print(f"✅ Utilisateur {username} vérifié et créé")
                return {'success': True, 'user': created_user}
            else:
                print(f"❌ Erreur vérification après création")
                return {'success': False, 'error': 'Erreur lors de la vérification après création'}
                
        except sqlite3.IntegrityError as e:
            print(f"❌ Erreur intégrité SQLite: {e}")
            if 'UNIQUE' in str(e):
                return {'exists': True, 'error': 'Le nom d\'utilisateur existe déjà'}
            else:
                return {'success': False, 'error': f'Erreur contrainte: {str(e)}'}
        except Exception as e:
            print(f"❌ Erreur création utilisateur: {e}")
            return {'success': False, 'error': f'Erreur technique: {str(e)}'}
        finally :
            conn.close()
            print(f"=== CREATE USER END ===")

    def createUserWithRole(self, username, password, role='admin'):
        """ Crée un nouvel utilisateur avec rôle explicite - méthode dédiée pour l'admin """
        return self.createUser(username, password, role)

    def getAllUsers(self):
        """ Récupère tous les utilisateurs """
        conn = self.getDbConnection()
        try:
            cursor = conn.execute("""
                SELECT id, username, role, created_at 
                FROM utilisateur 
                ORDER BY created_at DESC
            """)
            users = []
            for row in cursor.fetchall():
                user_dict = dict(row)
                users.append(user_dict)
            return users
        except Exception as e:
            print(f"Erreur getAllUsers: {e}")
            return []
        finally:
            conn.close()

    def deleteUser(self, user_id):
        """ Supprime un utilisateur par son ID """
        conn = self.getDbConnection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM utilisateur WHERE id = ?", (user_id,))
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Erreur deleteUser: {e}")
            return False
        finally:
            conn.close()