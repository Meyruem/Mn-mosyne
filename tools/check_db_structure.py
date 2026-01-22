#!/usr/bin/env python3
"""
Vérification de la structure de la base de données
"""

import sqlite3
import os

def check_db_structure():
    """Vérification de la base de données mnemosyne.db"""
    
    db_path = 'mnemosyne.db'
    if os.path.exists(db_path):
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Vérification des tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        print('Tables dans la base:')
        for table in tables:
            print(f'  {table[0]}')
        
        # Vérification de la structure de la table ETUDIANT
        if any('ETUDIANT' in str(table) for table in tables):
            cursor.execute('PRAGMA table_info(ETUDIANT)')
            columns = cursor.fetchall()
            print('\nColonnes de ETUDIANT:')
            for col in columns:
                print(f'  {col[1]} ({col[2]})')
        
        # Vérification des données
        cursor.execute('SELECT COUNT(*) FROM ETUDIANT')
        count = cursor.fetchone()[0]
        print(f'\nNombre total d\'étudiants: {count}')
        
        # Vérification des années et formations
        cursor.execute('SELECT DISTINCT annee, formation FROM ETUDIANT LIMIT 10')
        samples = cursor.fetchall()
        print('\nExemples année/formation:')
        for sample in samples:
            print(f'  {sample[0]} - {sample[1]}')
        
        # Vérification des décisions
        cursor.execute('SELECT DISTINCT decision FROM ETUDIANT WHERE decision IS NOT NULL')
        decisions = cursor.fetchall()
        print('\nTypes de décisions:')
        for decision in decisions:
            print(f'  {decision[0]}')
        
        # Test des requêtes SQL
        print('\n=== TEST DES REQUÊTES SQL ===')
        
        # Test 1: Comptage total
        cursor.execute('SELECT COUNT(DISTINCT id) as total FROM ETUDIANT WHERE annee = ? AND formation = ?', ('2023', 'INFO'))
        total_result = cursor.fetchone()
        print(f'Total 2023/INFO: {total_result[0]}')
        
        # Test 2: Décisions par type
        cursor.execute('SELECT decision, COUNT(*) as count FROM ETUDIANT WHERE annee = ? AND formation = ? GROUP BY decision', ('2023', 'INFO'))
        decisions_results = cursor.fetchall()
        print('Décisions 2023/INFO:')
        for row in decisions_results:
            print(f'  {row[0]}: {row[1]}')
        
        conn.close()
    else:
        print('Base de données mnemosyne.db non trouvée')

if __name__ == "__main__":
    check_db_structure()
