#!/usr/bin/env python3
"""
Vérifie et nettoie la base de données pour les tests
"""

import sqlite3
import os

def check_and_clean_db():
    """Vérifie la base et supprime les utilisateurs de test"""
    
    db_path = 'mnemosyne.db'
    abs_path = os.path.abspath(db_path)
    
    print(f"DB PATH: {abs_path}")
    print(f"DB EXISTS: {os.path.exists(abs_path)}")
    
    try:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # Lister tous les utilisateurs
        cursor.execute("SELECT id, username, role, created_at FROM utilisateur ORDER BY id")
        users = cursor.fetchall()
        
        print(f"\n📋 UTILISATEURS EN BASE ({len(users)}):")
        for user in users:
            print(f"  ID: {user['id']}, Username: '{user['username']}', Role: {user['role']}, Created: {user['created_at']}")
        
        # Supprimer les utilisateurs de test (sauf admin principal)
        test_users = ['adem', 'testuser', 'caca', 'ademé']
        deleted_count = 0
        
        for username in test_users:
            cursor.execute("DELETE FROM utilisateur WHERE username = ?", (username,))
            if cursor.rowcount > 0:
                print(f"🗑️  Supprimé: {username} ({cursor.rowcount} ligne(s))")
                deleted_count += cursor.rowcount
        
        if deleted_count > 0:
            conn.commit()
            print(f"✅ {deleted_count} utilisateur(s) de test supprimé(s)")
        else:
            print("ℹ️  Aucun utilisateur de test à supprimer")
        
        # Vérifier après nettoyage
        cursor.execute("SELECT COUNT(*) as count FROM utilisateur")
        count = cursor.fetchone()['count']
        print(f"\n📊 UTILISATEURS RESTANTS: {count}")
        
        conn.close()
        
    except Exception as e:
        print(f"❌ Erreur: {e}")

if __name__ == "__main__":
    check_and_clean_db()
