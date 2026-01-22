#!/usr/bin/env python3
"""
Vérification complète de la structure de la base de données
"""

import sqlite3
import os

def check_db_complete():
    """Vérification complète de la base de données mnemosyne.db"""
    
    db_path = 'mnemosyne.db'
    if os.path.exists(db_path):
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Vérification de toutes les tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        print('Tables dans la base:')
        for table in tables:
            print(f'  {table[0]}')
        
        # Structure détaillée de chaque table
        for table_name in [table[0] for table in tables]:
            print(f'\n=== Structure de {table_name} ===')
            cursor.execute(f'PRAGMA table_info({table_name})')
            columns = cursor.fetchall()
            for col in columns:
                print(f'  {col[1]} ({col[2]})')
            
            # Nombre d'enregistrements
            cursor.execute(f'SELECT COUNT(*) FROM {table_name}')
            count = cursor.fetchone()[0]
            print(f'  Nombre d\'enregistrements: {count}')
            
            # Exemples de données
            if count > 0:
                cursor.execute(f'SELECT * FROM {table_name} LIMIT 3')
                samples = cursor.fetchall()
                print(f'  Exemples:')
                for i, sample in enumerate(samples):
                    print(f'    {i+1}: {sample}')
        
        conn.close()
    else:
        print('Base de données mnemosyne.db non trouvée')

if __name__ == "__main__":
    check_db_complete()
