#!/usr/bin/env python3
"""
Debug simple de l'ajout d'utilisateur
"""

import sqlite3
import os
from service.AdminService import AdminService

def debug_add_user():
    """Debug de l'ajout d'utilisateur"""
    
    print("=== DEBUG ADD USER ===")
    
    # Vérifier la base de données
    db_path = os.path.abspath('mnemosyne.db')
    print(f"DB PATH: {db_path}")
    print(f"DB EXISTS: {os.path.exists(db_path)}")
    
    # Vérifier les utilisateurs existants
    conn = sqlite3.connect('mnemosyne.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.execute("SELECT username FROM utilisateur")
    existing_users = [row['username'] for row in cursor.fetchall()]
    conn.close()
    
    print(f"USERS EXISTANTS: {existing_users}")
    
    # Test du service
    admin_service = AdminService()
    
    print("\n=== TEST 1: AJOUTER 'adem' ===")
    result1 = admin_service.addUser("adem", "testpass123", "admin")
    print(f"RÉSULTAT 1: {result1}")
    
    print("\n=== TEST 2: AJOUTER 'adem' (2e fois) ===")
    result2 = admin_service.addUser("adem", "testpass456", "admin")
    print(f"RÉSULTAT 2: {result2}")
    
    print("\n=== TEST 3: AJOUTER '' (vide) ===")
    result3 = admin_service.addUser("", "testpass123", "admin")
    print(f"RÉSULTAT 3: {result3}")
    
    # Vérifier les utilisateurs finaux
    conn = sqlite3.connect('mnemosyne.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.execute("SELECT id, username, role FROM utilisateur ORDER BY id")
    final_users = cursor.fetchall()
    conn.close()
    
    print(f"\nUSERS FINAUX:")
    for user in final_users:
        print(f"  ID: {user['id']}, Username: '{user['username']}', Role: {user['role']}")

if __name__ == "__main__":
    debug_add_user()
