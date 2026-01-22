#!/usr/bin/env python3
"""
Migration du mot de passe admin de bcrypt vers werkzeug
"""

import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

def migrate_admin_password():
    """Migration du mot de passe admin"""
    
    print("=== MIGRATION ADMIN PASSWORD ===")
    
    try:
        conn = sqlite3.connect('mnemosyne.db')
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # Vérifier l'admin actuel
        cursor.execute("SELECT id, username, password, role FROM utilisateur WHERE username = 'admin'")
        admin = cursor.fetchone()
        
        if admin:
            print(f"Admin trouvé: ID={admin['id']}, Username={admin['username']}")
            print(f"Password hash actuel: {admin['password'][:50]}...")
            
            # Générer un nouveau hash avec werkzeug
            new_password = "admin"
            new_hash = generate_password_hash(new_password)
            
            print(f"Nouveau hash werkzeug: {new_hash[:50]}...")
            
            # Mettre à jour le mot de passe
            cursor.execute("""
                UPDATE utilisateur 
                SET password = ? 
                WHERE username = 'admin'
            """, (new_hash,))
            
            conn.commit()
            print("✅ Mot de passe admin migré vers werkzeug")
            
            # Vérifier la migration
            cursor.execute("SELECT password FROM utilisateur WHERE username = 'admin'")
            updated = cursor.fetchone()
            
            if check_password_hash(updated['password'], new_password):
                print("✅ Vérification du nouveau hash réussie")
            else:
                print("❌ Vérification du nouveau hash échouée")
                
        else:
            print("❌ Admin non trouvé en base")
            
        conn.close()
        
    except Exception as e:
        print(f"❌ Erreur migration: {e}")

if __name__ == "__main__":
    migrate_admin_password()
