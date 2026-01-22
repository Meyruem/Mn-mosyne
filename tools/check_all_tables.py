#!/usr/bin/env python3
"""
Script pour vérifier toutes les tables de la base de données
"""

import sqlite3

def check_all_tables():
    """Vérifie toutes les tables de la base de données"""
    
    try:
        conn = sqlite3.connect('mnemosyne.db')
        cursor = conn.cursor()
        
        # Obtenir toutes les tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        
        print("=== TABLES EXISTANTES ===")
        for table in tables:
            print(f"- {table[0]}")
        
        # Chercher des tables similaires à 'utilisateur'
        user_tables = [t[0] for t in tables if 'user' in t[0].lower() or 'util' in t[0].lower()]
        
        if user_tables:
            print(f"\n🔍 Tables potentiellement liées aux utilisateurs:")
            for table in user_tables:
                print(f"- {table}")
                
                # Vérifier la structure
                cursor.execute(f"PRAGMA table_info({table})")
                columns = cursor.fetchall()
                print(f"  Colonnes: {[col[1] for col in columns]}")
        else:
            print("\n❌ Aucune table liée aux utilisateurs trouvée")
        
        conn.close()
        
    except Exception as e:
        print(f"❌ Erreur: {e}")

if __name__ == "__main__":
    check_all_tables()
