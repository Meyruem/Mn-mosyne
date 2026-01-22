#!/usr/bin/env python3
"""
Script pour vérifier la structure de la table utilisateur
"""

import sqlite3

def check_table_structure():
    """Vérifie la structure de la table utilisateur"""
    
    try:
        conn = sqlite3.connect('mnemosyne.db')
        cursor = conn.cursor()
        
        # Obtenir la structure de la table
        cursor.execute("PRAGMA table_info(utilisateur)")
        columns = cursor.fetchall()
        
        print("=== STRUCTURE DE LA TABLE UTILISATEUR ===")
        for col in columns:
            print(f"Colonne: {col[1]}, Type: {col[2]}, NotNull: {col[3]}, Default: {col[4]}, PK: {col[5]}")
        
        # Vérifier si la table existe
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='utilisateur'")
        table_exists = cursor.fetchone()
        
        if table_exists:
            print("\n✅ Table 'utilisateur' existe")
        else:
            print("\n❌ Table 'utilisateur' n'existe pas")
        
        # Vérifier les données existantes
        cursor.execute("SELECT COUNT(*) FROM utilisateur")
        count = cursor.fetchone()[0]
        print(f"\n📊 Nombre d'utilisateurs: {count}")
        
        if count > 0:
            cursor.execute("SELECT id, username, role, created_at FROM utilisateur LIMIT 5")
            users = cursor.fetchall()
            print("\n📋 Utilisateurs existants:")
            for user in users:
                print(f"  ID: {user[0]}, Username: {user[1]}, Role: {user[2]}, Created: {user[3]}")
        
        conn.close()
        
    except Exception as e:
        print(f"❌ Erreur: {e}")

if __name__ == "__main__":
    check_table_structure()
