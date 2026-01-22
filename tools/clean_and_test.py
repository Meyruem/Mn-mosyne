#!/usr/bin/env python3
"""
Nettoie la base et teste avec un username unique
"""

import sqlite3
import os
from service.AdminService import AdminService

def clean_and_test():
    """Nettoie et teste avec un username unique"""
    
    print("=== CLEAN AND TEST ===")
    
    # Nettoyer les utilisateurs de test
    conn = sqlite3.connect('mnemosyne.db')
    cursor = conn.cursor()
    
    # Supprimer tous sauf l'admin principal
    cursor.execute("DELETE FROM utilisateur WHERE id > 1")
    deleted = cursor.rowcount
    conn.commit()
    conn.close()
    
    print(f"🗑️  {deleted} utilisateur(s) de test supprimé(s)")
    
    # Vérifier les utilisateurs restants
    conn = sqlite3.connect('mnemosyne.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.execute("SELECT id, username FROM utilisateur")
    users = cursor.fetchall()
    conn.close()
    
    print(f"📋 UTILISATEURS RESTANTS:")
    for user in users:
        print(f"  ID: {user['id']}, Username: '{user['username']}'")
    
    # Test avec un username unique
    admin_service = AdminService()
    
    print("\n=== TEST: AJOUTER 'adem' (BASE NETTOYÉE) ===")
    result = admin_service.addUser("adem", "testpass123", "admin")
    print(f"RÉSULTAT: {result}")
    
    # Vérifier l'utilisateur ajouté
    conn = sqlite3.connect('mnemosyne.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.execute("SELECT id, username, role, created_at FROM utilisateur ORDER BY id")
    final_users = cursor.fetchall()
    conn.close()
    
    print(f"\n📋 UTILISATEURS FINAUX:")
    for user in final_users:
        print(f"  ID: {user['id']}, Username: '{user['username']}', Role: {user['role']}")
    
    # Test 2: Ajouter le même username
    print("\n=== TEST 2: AJOUTER 'adem' (2E FOIS) ===")
    result2 = admin_service.addUser("adem", "testpass456", "admin")
    print(f"RÉSULTAT 2: {result2}")
    
    # Test 3: Username vide
    print("\n=== TEST 3: AJOUTER '' (VIDE) ===")
    result3 = admin_service.addUser("", "testpass123", "admin")
    print(f"RÉSULTAT 3: {result3}")

if __name__ == "__main__":
    clean_and_test()
