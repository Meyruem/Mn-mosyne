from flask import Blueprint, render_template, request, jsonify
from service.CohorteService import CohorteService
import sqlite3
import os

consultation_bp = Blueprint('consultation', __name__)
cohorte_service = CohorteService()


@consultation_bp.route('/consultation')
def index():
    """Page d'accueil : sélection de l'année et de la formation"""
    formations = cohorte_service.get_liste_formations()
    annees = cohorte_service.get_liste_annees()
    
    return render_template(
        'consultation/index.html',
        formations=formations,
        annees=annees
    )


@consultation_bp.route('/cohorte/<int:annee>/<string:formation>')
def afficher_cohorte(annee, formation):
    """Affiche le diagramme Sankey d'une cohorte"""
    donnees = cohorte_service.get_donnees_cohorte(annee, formation)
    
    return render_template(
        'consultation/cohorte.html',
        annee=annee,
        formation=formation,
        donnees=donnees
    )


@consultation_bp.route('/cohorte/<int:annee>/<string:formation>/<string:filtre>')
def afficher_cohorte_filtree(annee, formation, filtre):
    """Affiche une cohorte filtrée (ex: uniquement les redoublants)"""
    donnees = cohorte_service.get_donnees_cohorte_filtrees(annee, formation, filtre)
    
    return render_template(
        'consultation/cohorte.html',
        annee=annee,
        formation=formation,
        filtre=filtre,
        donnees=donnees
    )


@consultation_bp.route('/cohorte/<int:annee>/iut')
def afficher_iut_complet(annee):
    """Vue globale : toutes les formations de l'IUT"""
    donnees = cohorte_service.get_donnees_iut_complet(annee)
    
    return render_template(
        'consultation/cohorte_iut.html',
        annee=annee,
        donnees=donnees
    )


@consultation_bp.route('/api/cohorte/<int:annee>/<string:formation>')
def api_cohorte(annee, formation):
    """API JSON pour le diagramme Sankey (utilisée par le JavaScript)"""
    donnees = cohorte_service.get_donnees_cohorte(annee, formation)
    return jsonify(donnees)


@consultation_bp.route('/api/sankey')
def api_sankey():
    """API JSON pour le diagramme Sankey (utilisée par sankey.html)"""
    year = request.args.get('year')
    department = request.args.get("department", "").strip()
    
    # Logs de diagnostic
    print(f"=== DIAGNOSTIC API SANKEY ===")
    print(f"Year reçu: '{year}'")
    print(f"Department reçu: '{department}'")
    
    # Compatibilité SD → STID
    if department == "SD":
        department = "STID"
        print(f"Department converti: SD → STID")
    
    if not year or not department:
        print("ERREUR: Paramètres manquants")
        return jsonify({
            'total': 0,
            'indicateurs': {},
            'sankey': []
        })
    
    # Connexion à la base de données
    db_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'mnemosyne.db')
    print(f"Chemin absolu de la DB: {db_path}")
    
    if not os.path.exists(db_path):
        print("ERREUR: Base de données non trouvée")
        return jsonify({
            'total': 0,
            'indicateurs': {},
            'sankey': []
        })
    
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    try:
        # Conversion du format d'année si nécessaire
        year_filter = year
        if '/' in year:
            # Extraire l'année de début (ex: "2023/2024" -> "2023")
            year_filter = year.split('/')[0]
        print(f"Year filtré: '{year_filter}'")
        
        # Requête SQL pour compter les étudiants de la cohorte
        query_total = """
        SELECT COUNT(DISTINCT e.id_etudiant) as total
        FROM ETUDIANT e
        JOIN PARCOURS p ON e.id_etudiant = p.id_etudiant
        JOIN SEMESTRE_INSTANCE si ON p.id_formsemestre = si.id_formsemestre
        JOIN FORMATION f ON si.id_formation = f.id_formation
        JOIN DEPARTEMENT d ON f.id_departement = d.id_departement
        WHERE si.annee_scolaire = ? AND d.acronyme = ?
        """
        
        print(f"Requête SQL totale: {query_total}")
        print(f"Paramètres: ({year_filter}, {department})")
        
        cursor.execute(query_total, (year_filter, department))
        total_result = cursor.fetchone()
        total = total_result['total'] if total_result else 0
        
        print(f"Total étudiants: {total}")
        
        if total == 0:
            print("ERREUR: Aucun étudiant trouvé")
            return jsonify({
                'total': 0,
                'indicateurs': {},
                'sankey': []
            })
        
        # Requête SQL pour compter les décisions par type
        query_decisions = """
        SELECT p.decision_annee, COUNT(DISTINCT e.id_etudiant) as count
        FROM ETUDIANT e
        JOIN PARCOURS p ON e.id_etudiant = p.id_etudiant
        JOIN SEMESTRE_INSTANCE si ON p.id_formsemestre = si.id_formsemestre
        JOIN FORMATION f ON si.id_formation = f.id_formation
        JOIN DEPARTEMENT d ON f.id_departement = d.id_departement
        WHERE si.annee_scolaire = ? AND d.acronyme = ? AND p.decision_annee IS NOT NULL
        GROUP BY p.decision_annee
        ORDER BY count DESC
        """
        
        print(f"Requête SQL décisions: {query_decisions}")
        print(f"Paramètres: ({year_filter}, {department})")
        
        cursor.execute(query_decisions, (year_filter, department))
        decisions_results = cursor.fetchall()
        
        print(f"Nombre de lignes retournées: {len(decisions_results)}")
        
        # Mapping des codes de décision vers libellés
        decision_labels = {
            'ADM': 'Admis',
            'AJ': 'Ajourné',
            'PAS': 'Passage partiel',
            'RED': 'Redoublement',
            'NAR': 'Abandon',
            'ADJ': 'Admis jury',
            'DEF': 'Défaillant',
            'TFC': 'Transfert',
            'ABR': 'Abandon récent',
            'ATT': 'Attente',
            'PASD': 'Passage partiel',
            'ADSUP': 'Admission supérieure',
            'ABAN': 'Abandon',
            'ABL': 'Abandon long',
            'DEM': 'Démission',
            'PAS1NCI': 'Passage 1NCI'
        }
        
        # Construction des indicateurs
        indicateurs = {}
        sankey_flows = []
        sum_flows = 0
        
        for row in decisions_results:
            decision_code = row['decision_annee']
            count = row['count']
            
            print(f"Décision: {decision_code} = {count}")
            
            # Libellé de la décision
            label = decision_labels.get(decision_code, decision_code)
            
            # Ajouter aux indicateurs
            indicateurs[decision_code] = count
            sum_flows += count
            
            # Ajouter au flow Sankey
            sankey_flows.append({
                'source': 'Total',
                'target': label,
                'value': count
            })
        
        # Vérification de cohérence
        print(f"=== VÉRIFICATION COHÉRENCE ===")
        print(f"Total étudiants: {total}")
        print(f"Somme des flows: {sum_flows}")
        print(f"Différence: {sum_flows - total}")
        
        if sum_flows > total:
            print(f"⚠️  WARNING: Somme des flows ({sum_flows}) > total ({total})")
            print("⚠️  Certains étudiants sont comptés plusieurs fois")
        elif sum_flows < total:
            print(f"⚠️  WARNING: Somme des flows ({sum_flows}) < total ({total})")
            print("⚠️  Certains étudiants n'ont pas de décision")
        else:
            print(f"✅ COHÉRENCE: Somme des flows = total ({total})")
        
        result = {
            'total': total,
            'indicateurs': indicateurs,
            'sankey': sankey_flows
        }
        
        print(f"Résultat JSON: {result}")
        print("=== FIN DIAGNOSTIC ===")
        
        return jsonify(result)
        
    except Exception as e:
        print(f"ERREUR EXCEPTION: {e}")
        return jsonify({
            'total': 0,
            'indicateurs': {},
            'sankey': []
        })
    finally:
        conn.close()


def compute_scenario_ratio(year, department, niveau_source, decision):
    """Retourne (numerator, denominator) pour un scénario sur une cohorte (année+département+niveau)."""
    department = (department or '').strip()
    niveau_source = (niveau_source or '').strip()
    decision = (decision or '').strip()

    if department == 'SD':
        department = 'STID'

    if not year or not department or not niveau_source or not decision:
        return (0, 0)

    year_filter = year
    if '/' in year:
        year_filter = year.split('/')[0]

    niveau_to_semestre = {
        'BUT1': 1,
        'BUT2': 3,
        'BUT3': 5,
    }
    numero_semestre = niveau_to_semestre.get(niveau_source)
    if not numero_semestre:
        return (0, 0)

    db_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'mnemosyne.db')
    if not os.path.exists(db_path):
        return (0, 0)

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    try:
        query_den = """
        SELECT COUNT(DISTINCT e.id_etudiant) as total
        FROM ETUDIANT e
        JOIN PARCOURS p ON e.id_etudiant = p.id_etudiant
        JOIN SEMESTRE_INSTANCE si ON p.id_formsemestre = si.id_formsemestre
        JOIN FORMATION f ON si.id_formation = f.id_formation
        JOIN DEPARTEMENT d ON f.id_departement = d.id_departement
        WHERE si.annee_scolaire = ? AND d.acronyme = ? AND si.numero_semestre = ?
        """
        cursor.execute(query_den, (year_filter, department, numero_semestre))
        row = cursor.fetchone()
        denominator = row['total'] if row else 0

        if denominator == 0:
            return (0, 0)

        query_num = """
        SELECT COUNT(DISTINCT e.id_etudiant) as total
        FROM ETUDIANT e
        JOIN PARCOURS p ON e.id_etudiant = p.id_etudiant
        JOIN SEMESTRE_INSTANCE si ON p.id_formsemestre = si.id_formsemestre
        JOIN FORMATION f ON si.id_formation = f.id_formation
        JOIN DEPARTEMENT d ON f.id_departement = d.id_departement
        WHERE si.annee_scolaire = ? AND d.acronyme = ? AND si.numero_semestre = ? AND p.decision_annee = ?
        """
        cursor.execute(query_num, (year_filter, department, numero_semestre, decision))
        row = cursor.fetchone()
        numerator = row['total'] if row else 0

        return (numerator, denominator)
    finally:
        conn.close()


def compute_sankey_data(year, department):
    """Calcule les données Sankey (total/indicateurs/flows) pour un rendu serveur."""
    department = (department or '').strip()

    # Compatibilité SD → STID
    if department == 'SD':
        department = 'STID'

    if not year or not department:
        return {'total': 0, 'indicateurs': {}, 'sankey': []}

    db_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'mnemosyne.db')
    if not os.path.exists(db_path):
        return {'total': 0, 'indicateurs': {}, 'sankey': []}

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    try:
        year_filter = year
        if '/' in year:
            year_filter = year.split('/')[0]

        query_total = """
        SELECT COUNT(DISTINCT e.id_etudiant) as total
        FROM ETUDIANT e
        JOIN PARCOURS p ON e.id_etudiant = p.id_etudiant
        JOIN SEMESTRE_INSTANCE si ON p.id_formsemestre = si.id_formsemestre
        JOIN FORMATION f ON si.id_formation = f.id_formation
        JOIN DEPARTEMENT d ON f.id_departement = d.id_departement
        WHERE si.annee_scolaire = ? AND d.acronyme = ?
        """
        cursor.execute(query_total, (year_filter, department))
        total_result = cursor.fetchone()
        total = total_result['total'] if total_result else 0

        if total == 0:
            return {'total': 0, 'indicateurs': {}, 'sankey': []}

        query_decisions = """
        SELECT p.decision_annee, COUNT(DISTINCT e.id_etudiant) as count
        FROM ETUDIANT e
        JOIN PARCOURS p ON e.id_etudiant = p.id_etudiant
        JOIN SEMESTRE_INSTANCE si ON p.id_formsemestre = si.id_formsemestre
        JOIN FORMATION f ON si.id_formation = f.id_formation
        JOIN DEPARTEMENT d ON f.id_departement = d.id_departement
        WHERE si.annee_scolaire = ? AND d.acronyme = ? AND p.decision_annee IS NOT NULL
        GROUP BY p.decision_annee
        ORDER BY count DESC
        """
        cursor.execute(query_decisions, (year_filter, department))
        decisions_results = cursor.fetchall()

        decision_labels = {
            'ADM': 'Admis',
            'AJ': 'Ajourné',
            'PAS': 'Passage partiel',
            'RED': 'Redoublement',
            'NAR': 'Abandon',
            'ADJ': 'Admis jury',
            'DEF': 'Défaillant',
            'TFC': 'Transfert',
            'ABR': 'Abandon récent',
            'ATT': 'Attente',
            'PASD': 'Passage partiel',
            'ADSUP': 'Admission supérieure',
            'ABAN': 'Abandon',
            'ABL': 'Abandon long',
            'DEM': 'Démission',
            'PAS1NCI': 'Passage 1NCI'
        }

        indicateurs = {}
        sankey_flows = []

        for row in decisions_results:
            decision_code = row['decision_annee']
            count = row['count']
            label = decision_labels.get(decision_code, decision_code)
            indicateurs[decision_code] = count
            sankey_flows.append({'source': 'Total', 'target': label, 'value': count, 'decision': decision_code})

        return {'total': total, 'indicateurs': indicateurs, 'sankey': sankey_flows}
    finally:
        conn.close()


@consultation_bp.route('/etudiant/<string:etudiant_id>')
def detail_etudiant(etudiant_id):
    """Affiche le parcours détaillé d'un étudiant (ID hashé)"""
    etudiant = cohorte_service.get_details_etudiant(etudiant_id)
    
    return render_template(
        'consultation/etudiant.html',
        etudiant=etudiant
    )