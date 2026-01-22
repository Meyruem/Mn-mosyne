import sqlite3
import os
from model.UtilisateurDAO import UtilisateurDAO
from model.ScenarioDAO import ScenarioDAO

class AdminService:
    # Service pour gérer les admins et stats
    
    def __init__(self):
        self.dao = UtilisateurDAO()  # Initialise le DAO utilisateur
        self.scenario_dao = ScenarioDAO()

    def verifyUser(self, username, password):
        # Vérifie les identifiants via DAO
        user = self.dao.verifyUser(username, password)
        return user is not None

    def getAllUsers(self):
        """Récupère tous les utilisateurs depuis la BDD."""
        return self.dao.getAllUsers()

    def get_liste_scenarii(self):
        """Récupère la liste des scénarios"""
        try:
            print(f" Récupération des scénarios")
            return self.scenario_dao.findAll()
        except Exception as e:
            print(f"❌ Erreur récupération scénarios: {e}")
            return []

    def ajouter_scenario(self, formation, annee, niveau_source, destination, decision):
        """Crée un nouveau scénario persisté avec validation stricte."""
        print("=== AJOUTER SCENARIO (persisté) ===")

        departements_autorises = ['CJ', 'GEA', 'GEII', 'INFO', 'RT', 'STID']
        niveaux_autorises = ['BUT1', 'BUT2', 'BUT3']
        destinations_autorisees = ['BUT2', 'BUT3', 'DIPLOME', 'ABANDON']
        decisions_autorisees = ['ADM', 'AJ', 'PASD', 'RED', 'NAR', 'ADJ', 'ADSUP', 'DEM', 'DEF', 'ABL', 'ABAN']

        errors = []

        formation = (formation or '').strip()
        annee = (annee or '').strip()
        niveau_source = (niveau_source or '').strip()
        destination = (destination or '').strip()
        decision = (decision or '').strip()

        if not formation:
            errors.append('La formation est obligatoire')
        elif formation not in departements_autorises:
            errors.append('La formation doit être: ' + ', '.join(departements_autorises))

        if not annee:
            errors.append('L\'année est obligatoire')
        else:
            # Format attendu: 2023/2024 (on accepte aussi 2023)
            if '/' in annee:
                parts = annee.split('/')
                if len(parts) != 2 or not parts[0].isdigit() or not parts[1].isdigit() or int(parts[1]) != int(parts[0]) + 1:
                    errors.append('Année invalide (format attendu: 2023/2024)')
            else:
                if not annee.isdigit():
                    errors.append('Année invalide (format attendu: 2023/2024)')
                else:
                    annee = f"{annee}/{int(annee) + 1}"

        if not niveau_source:
            errors.append('Le niveau source est obligatoire')
        elif niveau_source not in niveaux_autorises:
            errors.append('Le niveau source doit être: ' + ', '.join(niveaux_autorises))

        if not destination:
            errors.append('La destination est obligatoire')
        elif destination not in destinations_autorisees:
            errors.append('La destination doit être: ' + ', '.join(destinations_autorisees))

        if not decision:
            errors.append('La décision est obligatoire')
        elif decision not in decisions_autorisees:
            errors.append('La décision doit être: ' + ', '.join(decisions_autorisees))

        if errors:
            return {'success': False, 'errors': errors}

        try:
            scenario = self.scenario_dao.create(
                formation=formation,
                annee=annee,
                niveau_source=niveau_source,
                destination=destination,
                decision=decision,
                is_active=1,
            )

            if not scenario:
                return {'success': False, 'errors': ['Erreur lors de la création du scénario']}

            return {'success': True, 'scenario': scenario}
        except Exception as e:
            print(f"❌ Erreur création scénario persisté: {e}")
            return {'success': False, 'errors': [f'Erreur technique: {str(e)}']}

    def supprimer_scenario_persisted(self, scenario_id):
        """Supprime un scénario persisté."""
        try:
            ok = self.scenario_dao.delete(scenario_id)
            return {'success': ok}
        except Exception as e:
            print(f"❌ Erreur suppression scénario: {e}")
            return {'success': False, 'error': str(e)}

    def creer_scenario(self, donnees):
        """Crée un nouveau scénario avec validation stricte"""
        print("=== CREER SCENARIO ===")

        print(f"Données: {donnees}")

        try:
            # Validation des types et valeurs autorisées
            errors = []

            # Validation formation
            if not donnees.get('formation') or str(donnees.get('formation')).strip() == '':
                errors.append('La formation est obligatoire')
            
            # Validation niveau_source
            niveau_source = donnees.get('niveau_source')
            if not niveau_source or str(niveau_source).strip() == '':
                errors.append('Le niveau source est obligatoire')
            else:
                niveaux_autorises = ['BUT1', 'BUT2', 'BUT3']
                if niveau_source not in niveaux_autorises:
                    errors.append(f'Le niveau source doit être: {", ".join(niveaux_autorises)}')
            
            # Validation code_scodoc
            code_scodoc = donnees.get('code_scodoc')
            if not code_scodoc or str(code_scodoc).strip() == '':
                errors.append('Le code SCODOC est obligatoire')
            else:
                codes_autorises = ['ADM', 'AJ', 'PASD', 'RED', 'NAR', 'ADJ']
                if code_scodoc not in codes_autorises:
                    errors.append(f'Le code SCODOC doit être: {", ".join(codes_autorises)}')
            
            # Validation label_mnemosyne
            label_mnemosyne = donnees.get('label_mnemosyne')
            if not label_mnemosyne or str(label_mnemosyne).strip() == '':
                errors.append('La destination est obligatoire')
            else:
                destinations_autorisees = ['BUT2', 'BUT3', 'DIPLOME', 'ABANDON']
                if label_mnemosyne not in destinations_autorisees:
                    errors.append(f'La destination doit être: {", ".join(destinations_autorisees)}')
            
            # Si erreurs de validation, retourner 400
            if errors:
                print(f"❌ Erreurs validation: {errors}")
                return {
                    'success': False,
                    'error': 'Erreurs de validation',
                    'details': errors
                }
            
            # Simulation de création (pour l'instant)
            import time
            scenario_id = len(self.get_liste_scenarii()) + 1
            
            result = {
                'success': True,
                'message': 'Scénario créé avec succès',
                'scenario': {
                    'id': scenario_id,
                    'formation': donnees.get('formation'),
                    'niveau_source': donnees.get('niveau_source'),
                    'code_scodoc': donnees.get('code_scodoc'),
                    'label_mnemosyne': donnees.get('label_mnemosyne'),
                    'created_at': time.strftime('%Y-%m-%d %H:%M:%S')
                }
            }
            
            print(f"✅ Scénario simulé créé: {scenario_id}")
            return result
            
        except Exception as e:
            print(f"❌ Erreur création scénario: {e}")
            return {
                'success': False,
                'error': f'Erreur technique: {str(e)}'
            }
    
    def modifier_scenario(self, scenario_id, donnees):
        """Modifie un scénario existant"""
        print(f"=== MODIFIER SCENARIO {scenario_id} ===")
        # TODO: Implémenter quand la table scenarios sera créée
        return {'success': True, 'message': 'Scénario modifié avec succès'}
    
    def supprimer_scenario(self, scenario_id):
        """Supprime un scénario"""
        print(f"=== SUPPRIMER SCENARIO {scenario_id} ===")
        # TODO: Implémenter quand la table scenarios sera créée
        return {'success': True, 'message': 'Scénario supprimé avec succès'}
    
    def get_logs_synchro(self):
        """Récupère les logs de synchronisation"""
        # TODO: Implémenter quand la table logs sera créée
        return []
    
    def deleteUser(self, user_id):
        """Supprime un utilisateur"""
        try:
            # Ne pas supprimer l'admin principal (id=1)
            if user_id == 1:
                return {
                    'success': False,
                    'error': 'Impossible de supprimer l\'administrateur principal'
                }
            
            result = self.dao.deleteUser(user_id)
            
            if result:
                print(f"✅ Utilisateur {user_id} supprimé")
                return {
                    'success': True,
                    'message': 'Utilisateur supprimé avec succès'
                }
            else:
                print(f"❌ Échec suppression utilisateur {user_id}")
                return {
                    'success': False,
                    'error': 'Utilisateur non trouvé'
                }
                
        except Exception as e:
            print(f"❌ Erreur suppression utilisateur: {e}")
            return {
                'success': False,
                'error': f'Erreur technique: {str(e)}'
            }
    
    def addUser(self, username, password, role='admin'):
        """Ajoute un nouvel utilisateur avec validation et sécurité"""
        try:
            # Validation des entrées
            if not username or not username.strip():
                return {
                    'success': False,
                    'error': 'Le nom d\'utilisateur ne peut pas être vide'
                }
            
            if not password or not password.strip():
                return {
                    'success': False,
                    'error': 'Le mot de passe ne peut pas être vide'
                }
            
            # Nettoyage des données
            username = username.strip()
            password = password.strip()
            role = role.strip() if role else 'admin'
            
            # Appel au DAO pour créer l'utilisateur
            result = self.dao.createUser(username, password, role)
            
            # Gestion des réponses
            if isinstance(result, dict):
                if result.get('success'):
                    print(f"✅ Utilisateur {username} créé avec succès")
                    return {
                        'success': True,
                        'message': 'Utilisateur créé avec succès'
                    }
                else:
                    print(f"❌ Échec création utilisateur {username}: {result.get('error', 'Erreur inconnue')}")
                    return {
                        'success': False,
                        'error': result.get('error', 'Erreur lors de la création de l\'utilisateur')
                    }
            else:
                # Cas où le DAO retourne juste True/False
                if result:
                    print(f"✅ Utilisateur {username} créé avec succès")
                    return {
                        'success': True,
                        'message': 'Utilisateur créé avec succès'
                    }
                else:
                    print(f"❌ Échec création utilisateur {username}")
                    return {
                        'success': False,
                        'error': 'Ce nom d\'utilisateur existe déjà'
                    }
                    
        except Exception as e:
            print(f"❌ Erreur technique lors de la création de l'utilisateur: {e}")
            return {
                'success': False,
                'error': f'Erreur technique: {str(e)}'
            }
    
    def get_stats_dashboard(self):
        # Récupère les stats du dashboard
        import sqlite3
        conn = sqlite3.connect('mnemosyne.db')
        conn.row_factory = sqlite3.Row  # Pour avoir des dictionnaires
        try:
            stats = {}
            
            # Vérifier si les tables existent
            cursor = conn.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tables = [row[0] for row in cursor.fetchall()]
            
            # Compter les étudiants si la table existe
            if 'ETUDIANT' in tables:
                cursor = conn.execute('SELECT COUNT(*) as count FROM ETUDIANT')
                stats['nb_etudiants'] = cursor.fetchone()['count']
            elif 'etudiants' in tables:
                cursor = conn.execute('SELECT COUNT(*) as count FROM etudiants')
                stats['nb_etudiants'] = cursor.fetchone()['count']
            else:
                stats['nb_etudiants'] = 0
            
            # Compter les formations si la table existe
            if 'FORMATION' in tables:
                cursor = conn.execute('SELECT COUNT(*) as count FROM FORMATION')
                stats['nb_formations'] = cursor.fetchone()['count']
            else:
                stats['nb_formations'] = 0
            
            # Compter les semestres si la table existe
            if 'SEMESTRE_INSTANCE' in tables:
                cursor = conn.execute('SELECT COUNT(*) as count FROM SEMESTRE_INSTANCE')
                stats['nb_semestres'] = cursor.fetchone()['count']
            else:
                stats['nb_semestres'] = 0
            
            # Compter les parcours si la table existe
            if 'parcours' in tables:
                cursor = conn.execute('SELECT COUNT(*) as count FROM parcours')
                stats['nb_parcours'] = cursor.fetchone()['count']
            elif 'PARCOURS' in tables:
                cursor = conn.execute('SELECT COUNT(*) as count FROM PARCOURS')
                stats['nb_parcours'] = cursor.fetchone()['count']
            else:
                stats['nb_parcours'] = 0
            
            # Compter les départements si la table existe
            if 'DEPARTEMENT' in tables:
                cursor = conn.execute('SELECT COUNT(*) as count FROM DEPARTEMENT')
                stats['nb_departements'] = cursor.fetchone()['count']
            else:
                stats['nb_departements'] = 0
            
            return stats
            
        finally:
            conn.close()

    def synchroniser_avec_scodoc(self):
        """Synchronise les données depuis les fichiers JSON SCODOC existants."""
        try:
            print("=== SYNCHRONISATION SCODOC ===")
            
            # Vérifier l'existence des fichiers JSON critiques
            data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static', 'data')
            
            fichiers_requis = [
                'departements.json',
                'formations.json', 
                'formsemestres_2022.json',
                'formsemestres_2023.json',
                'formsemestres_2024.json'
            ]
            
            fichiers_manquants = []
            fichiers_presents = []
            
            for fichier in fichiers_requis:
                chemin = os.path.join(data_dir, fichier)
                if os.path.exists(chemin):
                    fichiers_presents.append(fichier)
                else:
                    fichiers_manquants.append(fichier)
            
            print(f"Fichiers présents: {len(fichiers_presents)}/{len(fichiers_requis)}")
            print(f"Fichiers manquants: {fichiers_manquants}")
            
            # Si on a script_import_final.py, l'utiliser
            script_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'script_import_final.py')
            if os.path.exists(script_path):
                print("Utilisation du script d'import existant")
                try:
                    # Importer et exécuter le script
                    import sys
                    sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
                    import script_import_final
                    
                    # Exécuter l'import
                    script_import_final.initialiser_bdd()
                    script_import_final.importer_departements()
                    script_import_final.importer_formations()
                    script_import_final.importer_semestres()
                    script_import_final.importer_etudiants()
                    script_import_final.importer_parcours()
                    
                    return {
                        'success': True,
                        'message': 'Synchronisation réussie avec script_import_final.py',
                        'stats': {
                            'fichiers_traites': len(fichiers_presents),
                            'fichiers_manquants': len(fichiers_manquants),
                            'methode': 'script_import_final'
                        }
                    }
                except Exception as e:
                    print(f"Erreur script_import_final: {e}")
                    return {
                        'success': False,
                        'message': f'Erreur lors de l\'import: {str(e)}',
                        'stats': {}
                    }
            
            # Fallback: vérification simple des données
            if len(fichiers_presents) >= 3:  # Au moins 3 fichiers critiques
                try:
                    # Compter les enregistrements dans chaque table
                    conn = sqlite3.connect('mnemosyne.db')
                    cursor = conn.cursor()
                    
                    stats = {}
                    
                    # Vérifier les tables principales
                    tables = ['DEPARTEMENT', 'FORMATION', 'SEMESTRE_INSTANCE', 'ETUDIANT', 'PARCOURS']
                    for table in tables:
                        try:
                            cursor.execute(f'SELECT COUNT(*) as count FROM {table}')
                            stats[table.lower()] = cursor.fetchone()[0]
                        except:
                            stats[table.lower()] = 0
                    
                    # Compter quelques fichiers de décisions
                    decisions_files = [f for f in os.listdir(data_dir) if f.startswith('decisions_jury_')]
                    stats['fichiers_decisions'] = len(decisions_files)
                    
                    conn.close()
                    
                    return {
                        'success': True,
                        'message': 'Données SCODOC déjà disponibles. Synchronisation locale vérifiée.',
                        'stats': stats
                    }
                    
                except Exception as e:
                    print(f"Erreur fallback: {e}")
                    return {
                        'success': False,
                        'message': f'Erreur lors de la vérification locale: {str(e)}',
                        'stats': {}
                    }
            else:
                return {
                    'success': False,
                    'message': f'Fichiers SCODOC manquants: {", ".join(fichiers_manquants)}',
                    'stats': {
                        'fichiers_presents': len(fichiers_presents),
                        'fichiers_manquants': len(fichiers_manquants),
                        'liste_manquants': fichiers_manquants
                    }
                }
                
        except Exception as e:
            print(f"Erreur générale synchronisation: {e}")
            return {
                'success': False,
                'message': f'Erreur technique: {str(e)}',
                'stats': {}
            }
