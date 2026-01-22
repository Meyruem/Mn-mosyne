#!/usr/bin/env python3
"""
Vérification des mots de passe en base
"""

import sqlite3

def check_user_passwords():
    """Vérifie les mots de passe stockés"""
    
    print("=== VÉRIFICATION MOTS DE PASSE ===\n")
    
    try:
        conn = sqlite3.connect('mnemosyne.db')
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # Lister tous les utilisateurs avec leurs mots de passe
        cursor.execute("SELECT id, username, password, role FROM utilisateur")
        users = cursor.fetchall()
        
        print(f"Utilisateurs en base ({len(users)}):")
        for user in users:
            password_hash = user['password']
            print(f"  ID: {user['id']}")
            print(f"  Username: {user['username']}")
            print(f"  Role: {user['role']}")
            print(f"  Password hash: '{password_hash}'")
            print(f"  Password length: {len(password_hash)}")
            print(f"  Password empty: {password_hash == ''}")
            print()
        
        conn.close()
        
    except Exception as e:
        print(f"❌ Erreur: {e}")

if __name__ == "__main__":
    check_user_passwords()
