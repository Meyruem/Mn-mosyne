#!/usr/bin/env python3
"""
Test des requêtes SQL pour l'API Sankey
"""

import sqlite3
import os

def test_sql_queries():
    """Test des requêtes SQL utilisées dans l'API Sankey"""
    
    db_path = 'mnemosyne.db'
    if not os.path.exists(db_path):
        print('Base de données mnemosyne.db non trouvée')
        return
    
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    print("=== TEST DES REQUÊTES SQL ===\n")
    
    # Test 1: Vérification des années disponibles
    print("1. Années disponibles:")
    cursor.execute("SELECT DISTINCT annee_scolaire FROM SEMESTRE_INSTANCE ORDER BY annee_scolaire")
    annees = cursor.fetchall()
    for annee in annees:
        print(f"  {annee[0]}")
    
    print()
    
    # Test 2: Vérification des départements disponibles
    print("2. Départements disponibles:")
    cursor.execute("SELECT DISTINCT acronyme FROM DEPARTEMENT ORDER BY acronyme")
    departments = cursor.fetchall()
    for dept in departments:
        print(f"  {dept[0]}")
    
    print()
    
    # Test 3: Requête de comptage total
    print("3. Test requête de comptage total:")
    query_total = """
    SELECT COUNT(DISTINCT e.id_etudiant) as total
    FROM ETUDIANT e
    JOIN PARCOURS p ON e.id_etudiant = p.id_etudiant
    JOIN SEMESTRE_INSTANCE si ON p.id_formsemestre = si.id_formsemestre
    JOIN FORMATION f ON si.id_formation = f.id_formation
    JOIN DEPARTEMENT d ON f.id_departement = d.id_departement
    WHERE si.annee_scolaire = ? AND d.acronyme = ?
    """
    
    # Test avec différentes combinaisons
    test_combinations = [
        ('2023', 'INFO'),
        ('2022', 'INFO'),
        ('2023', 'GEA'),
        ('2021', 'GEII')
    ]
    
    for year, dept in test_combinations:
        cursor.execute(query_total, (year, dept))
        result = cursor.fetchone()
        print(f"  {year}/{dept}: {result['total'] if result else 0} étudiants")
    
    print()
    
    # Test 4: Requête de décisions
    print("4. Test requête de décisions:")
    query_decisions = """
    SELECT p.decision_annee, COUNT(*) as count
    FROM ETUDIANT e
    JOIN PARCOURS p ON e.id_etudiant = p.id_etudiant
    JOIN SEMESTRE_INSTANCE si ON p.id_formsemestre = si.id_formsemestre
    JOIN FORMATION f ON si.id_formation = f.id_formation
    JOIN DEPARTEMENT d ON f.id_departement = d.id_departement
    WHERE si.annee_scolaire = ? AND d.acronyme = ? AND p.decision_annee IS NOT NULL
    GROUP BY p.decision_annee
    ORDER BY count DESC
    """
    
    for year, dept in test_combinations:
        cursor.execute(query_decisions, (year, dept))
        results = cursor.fetchall()
        print(f"  Décisions {year}/{dept}:")
        if results:
            for row in results:
                print(f"    {row['decision_annee']}: {row['count']}")
        else:
            print("    Aucune décision trouvée")
    
    print()
    
    # Test 5: Vérification des types de décisions disponibles
    print("5. Types de décisions disponibles:")
    cursor.execute("SELECT DISTINCT decision_annee FROM PARCOURS WHERE decision_annee IS NOT NULL ORDER BY decision_annee")
    decisions = cursor.fetchall()
    for decision in decisions:
        print(f"  {decision[0]}")
    
    conn.close()

if __name__ == "__main__":
    test_sql_queries()
