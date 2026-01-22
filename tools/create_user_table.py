#!/usr/bin/env python3
"""
Script pour créer la table utilisateur avec la structure correcte
"""

import sqlite3
import bcrypt
from datetime import datetime

def create_user_table():
    """Crée la table utilisateur et insère un admin par défaut"""
    
    try:
        conn = sqlite3.connect('mnemosyne.db')
        cursor = conn.cursor()
        
        # Créer la table utilisateur
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS utilisateur (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                role TEXT DEFAULT 'admin',
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        print("✅ Table 'utilisateur' créée avec succès")
        
        # Vérifier si l'admin par défaut existe
        cursor.execute("SELECT COUNT(*) FROM utilisateur WHERE username = 'admin'")
        admin_exists = cursor.fetchone()[0]
        
        if admin_exists == 0:
            # Créer l'admin par défaut
            password = "admin"
            password_bytes = password.encode('utf-8')
            hashed_bytes = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
            password_hashed = hashed_bytes.decode('utf-8')
            
            cursor.execute("""
                INSERT INTO utilisateur (username, password, role, created_at)
                VALUES (?, ?, ?, ?)
            """, ('admin', password_hashed, 'admin', datetime.now().isoformat()))
            
            conn.commit()
            print("✅ Utilisateur 'admin' créé avec succès")
        else:
            print("ℹ️  Utilisateur 'admin' existe déjà")
        
        # Vérifier la structure
        cursor.execute("PRAGMA table_info(utilisateur)")
        columns = cursor.fetchall()
        
        print("\n📋 Structure de la table:")
        for col in columns:
            print(f"  {col[1]} ({col[2]}) {'NOT NULL' if col[3] else ''} {'PRIMARY KEY' if col[5] else ''}")
        
        # Vérifier les données
        cursor.execute("SELECT id, username, role, created_at FROM utilisateur")
        users = cursor.fetchall()
        
        print(f"\n👥 Utilisateurs ({len(users)}):")
        for user in users:
            print(f"  ID: {user[0]}, Username: {user[1]}, Role: {user[2]}, Created: {user[3]}")
        
        conn.close()
        
    except Exception as e:
        print(f"❌ Erreur: {e}")

if __name__ == "__main__":
    create_user_table()
